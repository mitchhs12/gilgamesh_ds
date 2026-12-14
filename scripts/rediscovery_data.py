"""Consecutive manuscript passages for one- and two-line gap simulations."""

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

if __package__:
    from . import control_panel as cp, ml_data as ml, passage_windows as pw
else:
    import control_panel as cp
    import ml_data as ml
    import passage_windows as pw

PANEL = ml.PANEL.parents[1] / "gaps" / "controls.json"
PANEL_HASH = "3dfcc07a396a0c35f89cc03fd3db8f00ced8b4c48dc1857e9a35e03965317211"
PER_WORK = 40
MIN_TOKENS = 3


@dataclass(frozen=True)
class Passage:
    chapter: str
    start: int  # One-based display position of the first flank.
    witness: str
    group: str
    lines: tuple[tuple[str, ...], ...]

    @property
    def width(self) -> int:
        return len(self.lines) - 2


def _passages(index, excluded=frozenset()):
    """Extend only while the display order and the manuscript's numbering agree."""
    for (chapter, start, witness), (first, _) in sorted(index.items()):
        lines = []
        for i in range(start, start + 4):
            pair = index.get((chapter, i, witness))
            if not pair or (chapter, i) in excluded:
                break
            row, entry = pair
            if row.group != first.group or sum(map(bool, row.tokens)) < MIN_TOKENS:
                break
            if lines and not pw._adjacent(previous, entry, 1):
                break
            lines.append(row.tokens)
            previous = entry
            if len(lines) >= 3:
                yield Passage(chapter, start, witness, first.group, tuple(lines))


def positives() -> list[Passage]:
    """Return every eligible Gilgamesh passage before any split or sampling."""
    ml._primary()
    blocked = ml._read(ml.PANEL, ml.PANEL_HASH)["blocked"]
    return list(_passages(pw._index(dict(cp.positives()), blocked)))


def _sample(passages):
    """Spread controls across groups and positions, without consulting any scores."""
    pools = defaultdict(list)
    for row in passages:
        pools[row.chapter, row.width].append(row)
    centers = set()
    for key in sorted(pools):
        candidates = pools[key]
        use, positions, starts = Counter(), Counter(), set()
        ties = {r: cp.digest(f"gaps-v1/{r.chapter}/{r.width}/{r.start}/{r.witness}") for r in candidates}

        def priority(row):
            overlap = sum(positions[i] for i in range(row.start, row.start + len(row.lines)))
            return use[row.group], overlap, ties[row]

        for _ in range(PER_WORK):
            available = (r for r in candidates if r.start not in starts and r.lines[1:-1] not in centers)
            chosen = min(available, key=priority, default=None)
            if chosen is None:
                break
            starts.add(chosen.start)
            centers.add(chosen.lines[1:-1])
            use[chosen.group] += 1
            positions.update(range(chosen.start, chosen.start + len(chosen.lines)))
            yield chosen


def prepare(directory):
    ml._primary()
    study = ml._read(ml.PANEL, ml.PANEL_HASH)
    other = dict(cp.sources(directory))
    for name, (_, _, _, sha) in ml.SOURCES.items():
        other[name] = ml._read(directory / f"ml_{name}.json", sha)
    excluded = ml._crossed({**dict(cp.positives()), **other})
    index = pw._index(other, study["blocked"])
    selected = list(_sample(_passages(index, excluded)))
    counts = Counter((r.chapter, r.width) for r in selected)
    if any(not counts[k, w] for k in other for w in (1, 2)):
        raise ValueError("A control chapter is missing an eligible gap width")
    return {
        "version": 1, "raw_sha256": study["raw_sha256"], "blocked": study["blocked"],
        "control_sha256": {**study["control_sha256"], **study["source_sha256"]},
        "passages": [{"chapter": r.chapter, "start": r.start, "witness": r.witness, "group": r.group,
                      "lines": [list(line) for line in r.lines]} for r in selected],
    }


def controls() -> list[Passage]:
    """Load the pinned controls without any external display files."""
    data = ml._read(PANEL, PANEL_HASH)
    return [Passage(**dict(r, lines=tuple(map(tuple, r["lines"])))) for r in data["passages"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="The nine local comparison chapter displays")
    parser.add_argument("--write", type=Path, help="Create a new control set instead of verifying it")
    args = parser.parse_args()
    data = prepare(args.directory)
    if args.write:
        args.write.parent.mkdir(exist_ok=True, parents=True)
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
    elif data != ml._read(PANEL, PANEL_HASH):
        raise ValueError("Rebuilt controls differ from the frozen passages")
    print(f"{len(data['passages'])} comparison passages")


if __name__ == "__main__":
    main()
