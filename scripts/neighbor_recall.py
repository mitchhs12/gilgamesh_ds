"""Estimate the recall cost of requiring an extra independent neighboring bigram.

Only true positives from the prior masked study are checked. A lack of an
additional row is a loss for this rule, not evidence against an attribution.
"""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

if __package__:
    from . import control_panel, gap_search, passage_windows, rediscover, rediscovery_data
else:
    import control_panel
    import gap_search
    import passage_windows
    import rediscover
    import rediscovery_data


# Digest of the sorted [fold, tablet, start, width, witness, group, flag] rows.
# A supplied CSV can skip the expensive ranking replay, but cannot change its outcomes.
OUTCOME_HASH = "f4fe600b5ac85380e8ec5feb15f31b43c76fb5d816dec00dfbafb287d083461e"


def _outcomes(cases):
    rows = sorted([int(r["fold"]), r["tablet"], int(r["display_start"]), int(r["width"]),
                   r["witness"], r["group"], r["flag"]] for r in cases)
    raw = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode()
    if hashlib.sha256(raw).hexdigest() != OUTCOME_HASH:
        raise ValueError("Rediscovery outcomes differ from the frozen trials")
    return {tuple(r[:-1]): r[-1] for r in rows}


def _pairs(tokens):
    return {g for g in gap_search.features(tokens)[0] if len(g) == 2}


def _evidence(passage, index, search):
    """Check just the next manuscript row outside each anchor, never a farther one."""
    gap = search.gap
    used = set()
    for side, line in [(False, passage.lines[0]), (True, passage.lines[-1])]:
        for row, _ in search.available(gap.boundary(side)):
            used.update(_pairs(line) & _pairs(row.tokens))

    events = Counter()
    for direction in (-1, 1):
        tablet, anchor = gap.boundary(direction > 0)
        outer = anchor + direction
        neighbor = index.get((tablet, outer, passage.witness))
        if not neighbor:
            continue
        row, entry = neighbor
        boundary = index[tablet, anchor, passage.witness][1]
        if (row.group != passage.group or sum(map(bool, row.tokens)) < 3
                or not passage_windows._adjacent(boundary, entry, direction)):
            continue
        events["extra_text"] += 1
        refs = search.available((tablet, outer))
        if not refs:
            continue
        events["aligned_reference"] += 1
        pairs = _pairs(row.tokens)
        if any(pairs & _pairs(r.tokens) for r, _ in refs):
            events["any_shared_pair"] += 1
        novel = pairs - used
        if any(novel & _pairs(r.tokens) for r, _ in refs):
            events["confirmed"] += 1
    return events


def _summary(counts):
    keys = ("trials", "original_true_flags", "extra_text", "aligned_reference",
            "any_shared_pair", "confirmed", "confirmed_both_sides")
    summary = {k: counts[k] for k in keys}
    original = counts["original_true_flags"]
    summary["lost"] = original - counts["confirmed"]
    summary["fraction_retained"] = counts["confirmed"] / original if original else None
    return summary


def run(trials_path=None):
    """Recompute original outcomes by default, or verify an existing trials CSV."""
    if trials_path is None:
        flags = _outcomes(rediscover.run())
    else:
        with Path(trials_path).open(encoding="utf-8", newline="") as f:
            flags = _outcomes(csv.DictReader(f))
    chapters = dict(control_panel.positives())
    data = rediscovery_data
    blocked = data.ml._read(data.PANEL, data.PANEL_HASH)["blocked"]
    index = passage_windows._index(chapters, blocked)
    selected = list(rediscover.disjoint(data._passages(index)))
    assigned = rediscover.assignments(selected)
    sizes = {t: len(ch["lines"]) for t, ch in chapters.items()}
    counts = {1: Counter(), 2: Counter()}
    for fold in range(rediscover.FOLDS):
        refs = [r for r, _ in index.values() if assigned.get(r.group) != fold]
        reference = gap_search.Reference(refs, sizes)
        for p in selected:
            if assigned[p.group] != fold:
                continue
            counter = counts[p.width]
            counter["trials"] += 1
            key = (fold + 1, p.chapter, p.start + 1, p.width, p.witness, p.group)
            flag = flags.pop(key, None)
            if flag is None:
                raise ValueError("Changed trial selection or group assignment")
            if flag != "true":
                continue
            counter["original_true_flags"] += 1
            search = reference.masked(gap_search.Gap(p.chapter, p.start + 1, p.width))
            events = _evidence(p, index, search)
            counter.update(events.keys())  # Count each event once per trial.
            counter["confirmed_both_sides"] += events["confirmed"] == 2
    if flags:
        raise ValueError("Incomplete trial replay")
    return {"overall": _summary(counts[1] + counts[2]),
            "by_width": {str(w): _summary(c) for w, c in counts.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=Path, help="Check frozen rediscovery CSV instead of recomputing")
    print(json.dumps(run(parser.parse_args().trials), indent=2))
