"""Index surviving gap boundaries and screen whole eBL exports locally."""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import control_panel, gap_dossier, gap_leads, gap_search, witnesses
else:
    import control_panel
    import gap_dossier
    import gap_leads
    import gap_search
    import witnesses


def stem(fid):
    """Drop a suffix after the accession number only for conservative exclusion."""
    return ".".join(fid.split(".")[:2])


def source_ids(chapters):
    indexed = defaultdict(set)
    for ch in chapters:
        text = ch["textId"]
        code = f"{text['genre']}/{int(text['category'])}/{int(text['index'])}"
        for m in ch["manuscripts"]:
            try:
                key = witnesses._identity(m)[0]
            except ValueError:
                continue
            indexed[key].add(code)
    return indexed


def known(chapters, editions):
    blocked = {stem(fid) for fid, codes in editions.items() if "L/1/4" in codes}
    for ch in chapters.values():
        blocked.update(witnesses._identity(m)[1] for m in ch["manuscripts"])
    prior = json.loads((gap_leads.ENSEMBLE.parent / "all_candidates.json").read_bytes())
    blocked.update(stem(r["fragment_id"]) for r in prior["already_known"])
    return blocked


def anchors(tokens):
    return {(a, b) for a, b in zip(tokens, tokens[1:]) if a and b}


def norm_lines(record):
    """Keep blank and damaged rows. Physical continuity requires later verification."""
    lines = []
    for i, line in enumerate(record["signs"].split("\n"), 1):
        tokens = [x if x != "X" else "" for x in line.split()]
        lines.append({"label": str(i), "tokens": tokens})
    return [lines]


def line_label(chapters, gap):
    rows = chapters[gap.tablet]["lines"]
    label = gap_dossier.printed(rows[gap.start - 1]["number"])
    if gap.width > 1:
        label += "–" + gap_dossier.printed(rows[gap.start + gap.width - 2]["number"])
    return label


def gap_id(gap):
    return f"{gap.tablet}/{gap.start}"


class Scanner:
    """Use the bigram requirement as an exact prefilter for the existing review rule."""

    def __init__(self, reference, gaps):
        self.searches = {g: reference.masked(g) for g in gaps}
        self.postings = defaultdict(set)
        self.stats = defaultdict(Counter)
        for g, search in self.searches.items():
            for right in (False, True):
                for row, _ in search.available(g.boundary(right)):
                    for pair in anchors(row.tokens):
                        self.postings[pair].add((g, right))

    def screen(self, fid, runs):
        """Check both actual and reversed line order without ever joining separate runs."""
        for run_number, run in enumerate(runs):
            if len(run) < 3:
                continue
            ready = defaultdict(set)
            sizes = [sum(map(bool, line["tokens"])) for line in run]
            for j, line in enumerate(run):
                if sizes[j] < 3:
                    continue
                hits = set()
                for pair in anchors(line["tokens"]):
                    hits.update(self.postings.get(pair, ()))
                for g, right in hits:
                    end = j + 1 + g.width
                    if end < len(run):
                        ready[end].add((g, not right))
                    if (g, right) not in ready[j]:
                        continue
                    start = j - 1 - g.width
                    if min(sizes[start:j+1]) < 3:
                        continue
                    a, b = tuple(run[start]["tokens"]), tuple(line["tokens"])
                    match = self.searches[g].match(a, b) if right else self.searches[g].match(b, a)
                    if not match.anchored:
                        continue
                    self.stats[g]["forward" if right else "reverse"] += 1
                    yield {"id": fid, "gap": gap_id(g), "run": run_number, "offset": start,
                           "reverse": not right, "width": g.width, "before": run[start]["label"],
                           "after": line["label"], "score": match.score,
                           "left": round(match.left.score, 8), "right": round(match.right.score, 8),
                           "left_ref": match.left.witness, "right_ref": match.right.witness,
                           "size": sizes[start:j+1]}


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def scan(path, chapter_file, mode):
    chapters = dict(control_panel.positives())
    gaps = list(gap_dossier.gaps(chapters))
    editions = source_ids(json.loads(chapter_file.read_bytes()))
    blocked = known(chapters, editions)
    if mode == "signs":
        if __package__:
            from . import sign_reference
        else:
            import sign_reference
        rows = sign_reference.load(chapter_file)
        extract = norm_lines
    elif mode == "atf":
        if __package__:
            from . import export_atf
        else:
            import export_atf
        rows = witnesses.extract_readings(chapters.items())
        extract = lambda item: export_atf.runs(item["atf"])
    else:
        raise ValueError("Unknown corpus format")

    ref = gap_search.Reference(rows, {t: len(c["lines"]) for t, c in chapters.items()})
    scanner = Scanner(ref, gaps)
    data = json.loads(path.read_bytes())
    if not isinstance(data, list) or not data:
        raise ValueError("Expected a nonempty fragment array")
    seen, excluded, matches = {}, set(), []
    duplicates = []
    totals = Counter()
    for record in data:
        fid = record["_id"]
        if not fid:
            raise ValueError("Blank fragment ID")
        if fid in seen:
            if seen[fid] != record:
                raise ValueError(f"Conflicting duplicate ID: {fid}")
            duplicates.append(fid)
            continue
        seen[fid] = record
        if stem(fid) in blocked:
            excluded.add(fid)
            continue
        runs = extract(record)
        totals["screened"] += 1
        totals["lines"] += sum(len(run) for run in runs)
        if not any(any(line["tokens"]) for run in runs for line in run):
            totals["no_tokens"] += 1
        if any(all(sum(map(bool, r["tokens"])) >= 3 for r in run[j:j+3])
               for run in runs for j in range(len(run)-2)):
            totals["has_triple"] += 1
        for hit in scanner.screen(fid, runs):
            hit["other_editions"] = sorted(editions.get(fid, ()))
            matches.append(hit)

    info = []
    for g, search in scanner.searches.items():
        counts = scanner.stats[g]
        ngram_edges = sum(any(anchors(row.tokens) for row, _ in search.available(g.boundary(edge)))
                          for edge in (False, True))
        info.append({"gap": gap_id(g), "printed": line_label(chapters, g), "width": g.width,
                     "edges": search.support(), "pair_edges": ngram_edges,
                     "forward": counts["forward"], "reverse": counts["reverse"]})
    matches.sort(key=lambda h: (h["reverse"], -h["score"], h["id"], h["gap"], h["run"], h["offset"]))
    return {"format": mode, "sha256": hash_file(path), "chapters_sha256": hash_file(chapter_file),
            "records": len(seen), "duplicates": duplicates, "excluded": sorted(excluded), "counts": dict(totals),
            "gaps": info, "hits": matches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=("signs", "atf"))
    parser.add_argument("fragments", type=Path)
    parser.add_argument("chapters", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = scan(args.fragments, args.chapters, args.format)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(result["records"], result["counts"], len(result["hits"]))


if __name__ == "__main__":
    main()
