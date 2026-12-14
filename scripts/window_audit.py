"""Freeze paired three-line readings at unused display positions, without scoring."""

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

if __package__:
    from . import control_panel as cp, controls, ml_data as ml, ml_stress, passage_windows as pw
else:
    import control_panel as cp
    import controls
    import ml_data as ml
    import ml_stress
    import passage_windows as pw

PANEL = ml.PANEL.with_name("window_audit.json")
PANEL_HASH = "05776229b274e27f4eb7f3f363b7eecd5420e5047d9dd5a6fb445e38ff273118"
WORKS = ml_stress.WORKS
WIDTH = 4
PER_WORK = 5
GROUP_LIMIT = 6


@dataclass
class _Window:
    item: dict
    positions: set
    texts: set
    sides: dict


def _candidate(item, index, excluded, forbidden):
    name, i, witness = item["chapter"], item["position"], item["witness"]
    positions = {(name, j) for j in (i - 1, i, i + 1)}
    if not positions.isdisjoint(excluded):
        return None
    row, center = index[name, i, witness]
    texts = {row.tokens}
    sides = {}
    for direction in (-1, 1):
        neighbor = index.get((name, i + direction, witness))
        if not neighbor or not pw._adjacent(center, neighbor[1], direction):
            return None
        other, entry = neighbor
        if other.group != row.group or sum(map(bool, other.tokens)) < WIDTH:
            return None
        kept = pw._nearest(other.tokens, direction, WIDTH)
        if other.tokens in texts or tuple(kept) in texts:
            return None
        texts.update((other.tokens, tuple(kept)))
        sides[str(direction)] = {"position": other.line, "printed": entry["line"]["prefix"],
                                 "tokens": kept}
    if not texts.isdisjoint(forbidden):
        return None
    return _Window(item, positions, texts, {"printed": center["line"]["prefix"],
                                            "labels": center["labels"], "sides": sides})


def _capacity(options):
    """Maximum disjoint length-three intervals in a single work, ignoring matches."""
    end = count = 0
    for i in sorted({y.item["position"] for x, y in options}):
        if i - 1 > end:
            count += 1
            end = i + 1
    return count


def _choose(pool, seed):
    """Start with the work with the least spare capacity and spread group use."""
    counts = Counter()
    left = {name: PER_WORK for name in WORKS}
    chosen = []

    def priority(pair):
        x, y = pair[0].item, pair[1].item
        tie = cp.digest(f"{seed}/{y['id']}/{x['id']}")
        return counts[y["group"]], counts[x["group"]], x["provenance"] != y["provenance"], tie

    while sum(left.values()):
        options = defaultdict(list)
        for x, y in pool:
            work = y.item["chapter"]
            if left[work] and counts[x.item["group"]] < GROUP_LIMIT:
                options[work].append((x, y))
        slack = {k: _capacity(options[k]) - n for k, n in left.items() if n}
        work = min(slack, key=lambda k: (slack[k], len(options[k]), k))
        if slack[work] < 0:
            return None
        x, y = min(options[work], key=priority)
        chosen.append((x, y))
        left[work] -= 1
        counts.update((x.item["group"], y.item["group"]))
        positions, texts = x.positions | y.positions, x.texts | y.texts
        pool = [pair for pair in pool if all(r.positions.isdisjoint(positions)
                                            and r.texts.isdisjoint(texts) for r in pair)]
    return chosen


def _exclude(prior, index, refs, training):
    positions = {(r.tablet, r.line) for r in refs}
    texts = {r.tokens for r in refs} | {tuple(r["tokens"]) for r in training}
    for pair in prior["pairs"]:
        for item in pair["items"]:
            for row in (item, *item["sides"].values()):
                pos = item["chapter"], row["position"]
                positions.add(pos)
                texts.add(index[(*pos, item["witness"])][0].tokens)
                if "tokens" in row:
                    texts.add(tuple(row["tokens"]))
    return positions, texts


def prepare(directory):
    panels = pw._panels()
    prior = ml._read(pw.PANEL, pw.PANEL_HASH)
    gilg, other = dict(cp.positives()), dict(cp.sources(directory))
    for name, (_, _, _, sha) in ml.SOURCES.items():
        other[name] = ml._read(directory / f"ml_{name}.json", sha)
    chapters = {**gilg, **other}
    index = pw._index(chapters, panels["transfer"]["blocked"])
    positives = [r for r, _ in index.values() if r.tablet in gilg]
    negatives = [r for r, _ in index.values() if r.tablet in WORKS]
    refs = [r for r in positives if not cp.held_out(r.group)]
    positions, texts = _exclude(prior, index, refs, panels["transfer"]["negatives"])
    positions.update(ml._crossed(chapters))

    def candidates(items):
        for item in items:
            window = _candidate(item, index, positions, texts)
            if window:
                yield window

    strata = defaultdict(list)
    for x in candidates(cp.eligible(positives, gilg, True)):
        strata[cp.stratum(x.item)].append(x)
    pool = [(x, y) for y in candidates(cp.eligible(negatives, other, False))
            for x in strata[cp.stratum(y.item)] if x.texts.isdisjoint(y.texts)]
    # Restart in a fixed order when greedy choices exhaust a required work.
    for seed in range(256):
        selected = _choose(pool, seed)
        if selected:
            pairs = [[x.item, y.item] for x, y in selected]
            windows = {controls.blind_id(r.item): r.sides for pair in selected for r in pair}
            previous_ids = {r["id"] for p in prior["pairs"] for r in p["items"]}
            if len(windows) != 2 * len(pairs) or not previous_ids.isdisjoint(windows):
                raise ValueError("Audit blind IDs collide")
            return {"version": 1, "prior_windows_sha256": pw.PANEL_HASH, "tie_seed": seed,
                    "pairs": pairs, "windows": windows}
    raise ValueError("Could not fill all six works under the disjointness constraints")


def load():
    """Return score-free matched pairs and anonymous left/right contexts."""
    pw.load()
    data = ml._read(PANEL, PANEL_HASH)
    windows = {key: {int(d): tuple(side["tokens"]) for d, side in item["sides"].items()}
               for key, item in data["windows"].items()}
    return data["pairs"], windows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="The nine local comparison chapter displays")
    parser.add_argument("--write", type=Path, help="Create a new file instead of checking the frozen one")
    args = parser.parse_args()
    panel = prepare(args.directory)
    if args.write:
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(panel, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif panel != ml._read(PANEL, PANEL_HASH):
        raise ValueError("Rebuilt windows differ from the frozen audit")
    print(f"{len(panel['pairs'])} new-position pairs")


if __name__ == "__main__":
    main()
