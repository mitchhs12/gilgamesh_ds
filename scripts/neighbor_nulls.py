"""Replay false flags and test evidence from the wrong candidate's own neighbors."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

if __package__:
    from . import control_panel as cp, gap_search, neighbor_recall, rediscover as rd
else:
    import control_panel as cp
    import gap_search
    import neighbor_recall
    import rediscover as rd


TRIALS_HASH = "9116d33868b8bcf934b9dbd9fac298f93c3d832b237d0d4ba26d1779166cb8da"


def _check_neighbors(candidate, index, search):
    """Align the control witness to the query coordinates without moving the reference."""
    gap = search.gap
    if candidate.width != gap.width:
        raise ValueError("Unexpected candidate width")
    aligned = {}
    for offset in (-1, 0, gap.width + 1, gap.width + 2):
        local = candidate.chapter, candidate.start + offset, candidate.witness
        if local not in index:
            if offset in (0, gap.width + 1):
                raise ValueError("Missing control boundary")
            continue
        row, entry = index[local]
        if offset in (0, gap.width + 1):
            if row.tokens != candidate.lines[offset] or row.group != candidate.group:
                raise ValueError("Control boundary differs from the scored candidate")
        aligned[gap.tablet, gap.start - 1 + offset, candidate.witness] = row, entry
    return neighbor_recall._evidence(candidate, aligned, search)


def run(folder: Path, trials: Path) -> dict:
    if hashlib.sha256(trials.read_bytes()).hexdigest() != TRIALS_HASH:
        raise ValueError("Changed rediscovery trials")
    with trials.open(encoding="utf-8", newline="") as f:
        records = list(csv.DictReader(f))
    neighbor_recall._outcomes(records)
    source = rd.data.ml._read(rd.data.PANEL, rd.data.PANEL_HASH)
    original = dict(cp.positives())
    other = dict(cp.sources(folder))
    for name, (_, _, _, sha) in rd.data.ml.SOURCES.items():
        other[name] = rd.data.ml._read(folder / f"ml_{name}.json", sha)
    index = rd.passage_windows._index(original, source["blocked"])
    extra = rd.passage_windows._index(other, source["blocked"])
    sizes = {t: len(d["lines"]) for t, d in original.items()}
    positives = list(rd.disjoint(rd.data._passages(index)))
    assigned = rd.assignments(positives)
    negatives = sorted(rd.data.controls(), key=rd.signature)
    cases = []
    for fold in range(rd.FOLDS):
        refs = [r for r, _ in index.values() if assigned.get(r.group) != fold]
        ref = gap_search.Reference(refs, sizes)
        held = sorted((p for p in positives if assigned[p.group] == fold), key=rd.signature)
        for row in records:
            if int(row["fold"]) != fold + 1 or (row["flag"] != "false" and row["empty_flag"] != "True"):
                continue
            gap = gap_search.Gap(row["tablet"], int(row["display_start"]), int(row["width"]))
            search = ref.masked(gap)
            epic = [p for p in held if p.width == gap.width]
            target, = [p for p in epic if (p.chapter, p.start + 1) == (gap.tablet, gap.start)]
            if (target.witness, target.group) != (row["witness"], row["group"]):
                raise ValueError("Held-out target changed")
            present, absent = rd.pools(target, epic, [p for p in negatives if p.width == gap.width])
            for mode, pool in (("false", present), ("empty", absent)):
                if mode == "false" and row["flag"] != "false":
                    continue
                if mode == "empty" and row["empty_flag"] != "True":
                    continue
                scores = [rd.compare(search, p.lines[0], p.lines[-1]) for p in pool]
                winner = rd.winner(search, scores)
                if winner is None or pool[winner] == target:
                    raise ValueError("Prior false flag did not reproduce")
                candidate = pool[winner]
                prefix = "empty" if mode == "empty" else "flag"
                if (candidate.chapter, candidate.witness) != (row[prefix+"_source"], row[prefix+"_witness"]):
                    raise ValueError("Winning candidate changed")
                context = index if candidate.chapter in original else extra
                events = _check_neighbors(candidate, context, search)
                cases.append(dict(mode=mode, tablet=gap.tablet, position=gap.start, width=gap.width,
                                  source=candidate.chapter, witness=candidate.witness, first=candidate.start,
                                  extra_text=events["extra_text"], aligned_reference=events["aligned_reference"],
                                  confirmed=bool(events["confirmed"])))
    out = {"trials": len(records), "cases": cases}
    for mode in ("false", "empty"):
        rows = [r for r in cases if r["mode"] == mode]
        out[mode + "_flags_before"] = len(rows)
        out[mode + "_flags_after"] = sum(r["confirmed"] for r in rows)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("trials", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.folder, args.trials), indent=2))
