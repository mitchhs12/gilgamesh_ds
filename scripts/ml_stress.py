"""Freeze a separate, score-free stress panel from original reference groups.

Each positive's entire manuscript group must be removed before fitting or scoring.
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import control_panel as cp, controls, ml_data as ml, witnesses
else:
    import control_panel as cp
    import controls
    import ml_data as ml
    import witnesses

PANEL = ml.PANEL.with_name("stress.json")
PANEL_HASH = "ec52262398e8bf7bbbed2b970f6f8d81002d039bad41b4041a1e7382ef6d23cc"
WORKS = (*cp.SOURCES, *ml.TEST)
PER_WORK = 9
GROUP_LIMIT = 6


def _sb_links(chapters):
    """Exclude sources and targets of SB Gilgamesh parallels, including cf. links."""
    excluded = set()
    targets = defaultdict(set)
    for name, chapter in chapters.items():
        for i, line in enumerate(chapter["lines"], 1):
            for link in (p for v in line["variants"] for p in v["parallelLines"]):
                target = link.get("chapter") or {}
                if (link.get("text") != {"genre": "L", "category": 1, "index": 4}
                        or target.get("stage") != "Standard Babylonian"):
                    continue
                excluded.add((name, i))
                number = link["lineNumber"]
                lo, hi = number.get("start", number)["number"], number.get("end", number)["number"]
                targets[target["name"].strip()].update(range(lo, hi + 1))
    # A printed number can differ from the display index. Include all suffixed
    # readings with the same number in the exclusion.
    for name, numbers in targets.items():
        for i, line in enumerate(chapters[name]["lines"], 1):
            n = line["number"]
            lo, hi = n.get("start", n)["number"], n.get("end", n)["number"]
            if not numbers.isdisjoint(range(lo, hi + 1)):
                excluded.add((name, i))
    return excluded


def _positives(refs, chapters, singles, copies):
    """Use the reference partition, so the primary query selector cannot be reused."""
    citations = {(t, witnesses._identity(m)[0]): m for t, d in chapters.items()
                 for m in d["manuscripts"] if m["type"] == "Library"}
    for r in refs:
        if (r.tablet, r.line) not in singles or copies[r.tokens] != 1:
            continue
        m = citations[r.tablet, r.witness]
        editions = cp.edition_ids(m)
        if not editions or sum(map(bool, r.tokens)) < cp.MIN_TOKENS:
            continue
        yield {"id": cp.digest(f"v1/{r.tablet}/{r.line}/{r.witness}")[:12],
               "chapter": r.tablet, "position": r.line, "group": r.group, "witness": r.witness,
               "period": m["period"], "provenance": m["provenance"],
               "editions": editions, "tokens": list(r.tokens)}


def _match(positive, negative):
    strata, options = defaultdict(list), defaultdict(list)
    for x in positive:
        strata[cp.stratum(x)].append(x)
    for y in negative:
        for x in strata[cp.stratum(y)]:
            if x["tokens"] != y["tokens"]:
                options[y["chapter"]].append((x, y))
    use, positions, texts, pairs = Counter(), set(), set(), []

    def priority(pair):
        x, y = pair
        return (use[y["group"]], use[x["group"]], x["provenance"] != y["provenance"],
                y["id"], x["id"])

    for _ in range(PER_WORK):
        for work in WORKS:
            choices = [(x, y) for x, y in options[work] if use[x["group"]] < GROUP_LIMIT
                       and all(ml._position(r) not in positions and tuple(r["tokens"]) not in texts
                               for r in (x, y))]
            if not choices:
                raise ValueError(f"Insufficient distinct stress pairs for {work}")
            pair = min(choices, key=priority)
            for r in pair:
                use[r["group"]] += 1
                positions.add(ml._position(r))
                texts.add(tuple(r["tokens"]))
            pairs.append(list(pair))
    return pairs


def prepare(directory):
    primary, refs = controls.load_panel()
    training, secondary, singles = ml.load()
    freeze = ml._read(ml.PANEL, ml.PANEL_HASH)
    gilg, other = dict(cp.positives()), dict(cp.sources(directory))
    for name, (_, _, _, sha) in ml.SOURCES.items():
        other[name] = ml._read(directory / f"ml_{name}.json", sha)
    rows = witnesses.extract_readings(other.items(), blocked_bases=freeze["blocked"])
    prior = [r for pair in primary + secondary for r in pair]
    excluded = _sb_links(gilg) | ml._crossed({**gilg, **other})
    excluded.update(ml._position(r) for r in prior)
    used = {tuple(r["tokens"]) for r in prior} | {r.tokens for r in training}
    train_groups = {r.group for r in training}
    copies = Counter(r.tokens for r in refs)

    def available(item):
        return (ml._position(item) not in excluded and tuple(item["tokens"]) not in used
                and item["group"] not in train_groups)

    pos = (x for x in _positives(refs, gilg, singles, copies) if available(x))
    neg = (y for y in cp.eligible(rows, other, False) if y["chapter"] in WORKS
           and available(y) and tuple(y["tokens"]) not in copies)
    return {"version": 1, "primary_sha256": ml.PRIMARY_HASH, "secondary_sha256": ml.PANEL_HASH,
            "pairs": _match(pos, neg)}


def load():
    """Return reference-group queries and matched controls. Fit separately by fold."""
    ml._primary()
    ml._read(ml.PANEL, ml.PANEL_HASH)
    return ml._read(PANEL, PANEL_HASH)["pairs"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="The nine local comparison chapter displays")
    parser.add_argument("--write", type=Path, help="Create a new panel instead of checking the frozen one")
    args = parser.parse_args()
    panel = prepare(args.directory)
    if args.write:
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(panel, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif panel != ml._read(PANEL, PANEL_HASH):
        raise ValueError("Stress panel differs from the frozen study")
    print(f"{len(panel['pairs'])} matched stress pairs")


if __name__ == "__main__":
    main()
