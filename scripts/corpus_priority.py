"""Audit and shortlist gap matches. Raw sign scores and reading scores are never pooled."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

if __package__:
    from . import (competing_passages, control_panel, controls, corpus_scan as scan,
                   export_atf, gap_dossier, gap_search, learned_ranker, ml_data, sign_reference, witnesses)
else:
    import competing_passages
    import control_panel
    import controls
    import corpus_scan as scan
    import export_atf
    import gap_dossier
    import gap_search
    import learned_ranker
    import ml_data
    import sign_reference
    import witnesses


class Ranker:
    """Reproduce the earlier supervised model on retained reading tokens only."""

    def __init__(self):
        _, refs = controls.load_panel()
        other, _, _ = ml_data.load()
        self.model = learned_ranker.LearnedRanker(refs, other)
        self.stems = {scan.stem(r.witness) for r in refs + other}
        self.copies = {r.tokens for r in refs + other}

    def evaluate(self, pairs):
        """Return separate margins. Skip training manuscripts and exact copies."""
        unique = list(dict.fromkeys(t for _, seq in pairs for t in seq))
        if not unique:
            return []
        predictions = dict(zip(unique, self.model.predict(unique), strict=True))
        scores = []
        for fid, seq in pairs:
            if scan.stem(fid) in self.stems or self.copies.intersection(seq):
                scores.append(None)
                continue
            values = [predictions[t]["ranker"] for t in seq]
            center = sum(values[1:-1]) / (len(values) - 2)
            scores.append(round(0.5 * center + 0.25 * (values[0] + values[-1]), 8))
        return scores


def runs_for(data, records, hit):
    record = records[hit["id"]]
    runs = scan.norm_lines(record) if data["format"] == "signs" else export_atf.runs(record["atf"])
    run = runs[hit["run"]]
    return tuple(tuple(row["tokens"]) for row in run[hit["offset"]:hit["offset"] + hit["width"] + 2])


def attach_margins(hits, scores):
    """Reciprocal rank fusion gives equal weight to text similarity and model order."""
    by_gap = defaultdict(list)
    for hit, value in zip(hits, scores, strict=True):
        hit["ml"] = value
        if value is not None and not hit["reverse"]:
            by_gap[hit["gap"]].append(hit)
    for items in by_gap.values():
        for key in ("score", "ml"):
            ranks = {v: i for i, v in enumerate(sorted((h[key] for h in items), reverse=True), 1)}
            for h in items:
                h[key + "_rank"] = ranks[h[key]]
        for h in items:
            h["fusion"] = round(1 / (60 + h["score_rank"]) + 1 / (60 + h["ml_rank"]), 10)


def best_by_gap(items, key="score"):
    grouped = defaultdict(list)
    for hit in items:
        if hit.get(key) is not None and not hit["reverse"] and hit["width"] <= 2:
            grouped[hit["gap"]].append(hit)
    for _, rows in sorted(grouped.items()):
        ordered = sorted(rows, key=lambda r: (-r[key], r["id"], r["run"], r["offset"]))
        yield ordered[0], len(ordered) == 1 or ordered[0][key] > ordered[1][key]


def analyze(path, chapters_file, results, ranker):
    if scan.hash_file(path) != results["sha256"] or scan.hash_file(chapters_file) != results["chapters_sha256"]:
        raise ValueError("Data have changed since screening")
    signs = results["format"] == "signs"
    chapters = dict(control_panel.positives())
    refs = sign_reference.load(chapters_file) if signs else witnesses.extract_readings(chapters.items())
    ref = gap_search.Reference(refs, {name: len(d["lines"]) for name, d in chapters.items()})
    gaps = {scan.gap_id(g): ref.masked(g) for g in gap_dossier.gaps(chapters)}
    records = {r["_id"]: r for r in json.loads(path.read_bytes())}
    hits = results["hits"]
    if signs:
        rivals = competing_passages.Competitors(chapters_file)
        results["comparison_coverage"] = dict(rivals.stats)
        for hit in hits:
            if not hit["reverse"]:
                seq = runs_for(results, records, hit)
                hit["competitor"] = rivals.compare(seq[0], seq[-1], hit["width"], hit["id"])
    else:
        pairs = [(h["id"], runs_for(results, records, h)) for h in hits]
        attach_margins(hits, ranker.evaluate(pairs))

    # Position is a separate decision from gap-specific candidate selection.
    checks = [h for h, _ in best_by_gap(hits)] if signs else [h for h in hits if not h["reverse"]]
    for h in checks:
        seq = runs_for(results, records, h)
        h["location_rank"] = gaps[h["gap"]].placement(seq[0], seq[-1])
    for key in (["score"] if signs else ["score", "fusion"]):
        for h, unique in best_by_gap(hits, key):
            h[key + "_winner"] = unique
    return results


def selections(signs, readings):
    """Verify each raw-sign leader, plus the reading and ML leaders independently."""
    rows = defaultdict(list)
    for source, k, label in [(signs, "score", "Sign index"),
                             (readings, "score", "Transliteration"),
                             (readings, "fusion", "ML reranking")]:
        for h, unique in best_by_gap(source["hits"], k):
            rows[h["id"]].append({"source": label, "gap": h["gap"], "unique": unique,
                                  "location_rank": h["location_rank"], "raw_score": h["score"]})
    return dict(sorted(rows.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Snapshot directory and scan results")
    args = parser.parse_args()
    base = args.folder
    ranker = Ranker()
    processed = []
    for tag, raw in [("archive", "archive_atf"), ("signs", "fragment_signs")]:
        data = json.loads((base / f"scan_{tag}.json").read_bytes())
        results = analyze(base / (raw + ".json"), base / "chapter_signs.json", data, ranker)
        (base / f"priority_{tag}.json").write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
        processed.append(results)
    selected = selections(processed[1], processed[0])
    (base / "selection.json").write_text(json.dumps(selected, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(selected)} distinct fragments to verify")


if __name__ == "__main__":
    main()
