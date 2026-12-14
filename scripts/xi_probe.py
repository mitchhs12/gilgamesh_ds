"""Sensitivity check for XI 286, with the gap occupying the tail of a line."""

import json
from pathlib import Path

if __package__:
    from . import control_panel, corpus_scan, export_atf, gap_search, sign_reference, witnesses
else:
    import control_panel
    import corpus_scan
    import export_atf
    import gap_search
    import sign_reference
    import witnesses

TARGET = gap_search.Gap("XI", 287, 1)


def cuts(search, runs, left_pairs, right_pairs):
    for run in runs:
        for a, b in zip(run, run[1:]):
            left, right = a["tokens"], tuple(b["tokens"])
            if (sum(map(bool, left)) < 4 or sum(map(bool, right)) < 3
                    or not corpus_scan.anchors(right).intersection(right_pairs)
                    or not corpus_scan.anchors(left).intersection(left_pairs)):
                continue
            for j in range(3, len(left)):
                if not left[j - 1] or sum(map(bool, left[:j])) < 3 or not any(left[j:]):
                    continue
                evidence = search.match(tuple(left[:j]), right)
                if evidence.anchored:
                    yield {"first": a["label"], "second": b["label"], "cut": j,
                           "score": evidence.score}


def sweep(folder):
    chapters = dict(control_panel.positives())
    sizes = {k: len(v["lines"]) for k, v in chapters.items()}
    ch_path = folder / "chapter_signs.json"
    blocked = corpus_scan.known(chapters, corpus_scan.source_ids(json.loads(ch_path.read_bytes())))
    out = {}
    for name, readings in [("fragment_signs", sign_reference.load(ch_path)),
                           ("archive_atf", witnesses.extract_readings(chapters.items()))]:
        search = gap_search.Reference(readings, sizes).masked(TARGET)
        pairs = [set().union(*(corpus_scan.anchors(r.tokens) for r, _ in search.available(TARGET.boundary(side))))
                 for side in (False, True)]
        best = {}
        for row in json.loads((folder / (name + ".json")).read_bytes()):
            fid = row["_id"]
            if corpus_scan.stem(fid) in blocked:
                continue
            runs = corpus_scan.norm_lines(row) if name == "fragment_signs" else export_atf.runs(row["atf"])
            match = max(cuts(search, runs, *pairs), key=lambda x: x["score"], default=None)
            if match:
                best[fid] = dict(match, id=fid)
        out[name] = sorted(best.values(), key=lambda x: (-x["score"], x["id"]))
    return out


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    base = parser.parse_args().folder
    result = sweep(base)
    (base / "xi_probe.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    for source, hits in result.items():
        print(source, len(hits), hits[:4])
