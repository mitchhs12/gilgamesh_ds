"""Look one row beyond each boundary in the saved full-corpus screens."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import (control_panel, corpus_scan, export_atf, gap_dossier, gap_search,
                   sign_reference, survey, witnesses)
else:
    import control_panel
    import corpus_scan
    import export_atf
    import gap_dossier
    import gap_search
    import sign_reference
    import survey
    import witnesses


def pairs_at(tokens, refs):
    source = corpus_scan.anchors(tokens)
    return set().union(*(source & corpus_scan.anchors(row.tokens) for row in refs))


def support(run, start, gap, by_position, reverse=False):
    """Require a *new* adjacent pair on the immediately preceding or following line."""
    step = gap.width + 1
    matched = set()
    for after in (False, True):
        i = start + (step if after != reverse else 0)
        matched.update(pairs_at(run[i]["tokens"], by_position.get(gap.boundary(after), ())))
    additional = []
    for i, after in [(start - 1, reverse), (start + step + 1, not reverse)]:
        if not 0 <= i < len(run):
            continue
        tokens = run[i]["tokens"]
        if sum(map(bool, tokens)) < 3:
            continue
        tablet, edge = gap.boundary(after)
        pos = edge + (1 if after else -1)
        extras = pairs_at(tokens, by_position.get((tablet, pos), ())) - matched
        if extras:
            additional.append({"label": run[i]["label"], "position": pos, "pairs": sorted(extras)})
    return additional


def evaluate(folder, tag):
    signs = tag == "signs"
    path = folder / ("fragment_signs.json" if signs else "archive_atf.json")
    source = survey.read(folder / f"priority_{tag}.json")
    if source["sha256"] != corpus_scan.hash_file(path):
        raise ValueError("Changed input")
    chapters = dict(control_panel.positives())
    gaps = {corpus_scan.gap_id(g): g for g in gap_dossier.gaps(chapters)}
    by_position = defaultdict(list)
    refs = sign_reference.load(folder / "chapter_signs.json") if signs else witnesses.extract_readings(chapters.items())
    ref = gap_search.Reference(refs, {t: len(ch["lines"]) for t, ch in chapters.items()})
    for r in refs:
        by_position[r.tablet, r.line].append(r)
    hits = defaultdict(list)
    for h in source["hits"]:
        hits[h["id"]].append(h)
    kept = []
    counts = Counter()
    for record in survey.read(path):
        fid = record["_id"]
        if fid not in hits:
            continue
        runs = corpus_scan.norm_lines(record) if signs else export_atf.runs(record["atf"])
        for h in hits.pop(fid):
            g = gaps[h["gap"]]
            run = runs[h["run"]]
            extra = support(run, h["offset"], g, by_position, h["reverse"])
            if not extra:
                continue
            counts["reversed" if h["reverse"] else "forward"] += 1
            if h["reverse"]:
                continue
            a = tuple(run[h["offset"]]["tokens"])
            b = tuple(run[h["offset"] + g.width + 1]["tokens"])
            rank = ref.masked(g).placement(a, b)
            kept.append(dict(h, extra=extra, location_rank=rank))
    if hits:
        raise ValueError("Missing records")
    return {"counts": dict(counts), "matches": sorted(kept, key=lambda h: (-h["score"], h["id"]))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    result = {tag: evaluate(folder, tag) for tag in ("archive", "signs")}
    (folder / "additional.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    for tag, values in result.items():
        matches = values["matches"]
        print(tag, values["counts"], "unique positions ranked first",
              sum(h["location_rank"] == 1 for h in matches))


if __name__ == "__main__":
    main()
