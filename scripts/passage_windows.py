"""Freeze matched context using display order and manuscript line numbers."""

import argparse
import json
from pathlib import Path

if __package__:
    from . import control_panel as cp, controls, ml_data as ml, ml_stress, witnesses
else:
    import control_panel as cp
    import controls
    import ml_data as ml
    import ml_stress
    import witnesses

PANEL = ml.PANEL.with_name("windows.json")
PANEL_HASH = "83cf7e08f4c3c5184f435d65371c24e0b4746ec0dc2b2f43019d54d3a14edae7"
MIN_SIDE, MAX_SIDE = 3, 8


def _panels():
    return {
        "primary": ml._primary(),
        "transfer": ml._read(ml.PANEL, ml.PANEL_HASH),
        "stress": ml._read(ml_stress.PANEL, ml_stress.PANEL_HASH),
    }


def _index(chapters, blocked):
    """Attach physical line metadata only to readings surviving witness extraction."""
    retained = witnesses.extract_readings(chapters.items(), blocked_bases=blocked)
    readings = {(r.tablet, r.line, r.witness): r for r in retained}
    result = {}
    for name, chapter in chapters.items():
        ids = {m["id"]: witnesses._identity(m)[0] for m in chapter["manuscripts"]}
        for i, display in enumerate(chapter["lines"], 1):
            for variant in display["variants"]:
                for entry in variant["manuscripts"]:
                    key = name, i, ids[entry["manuscriptId"]]
                    if key in readings:
                        if key in result:
                            raise ValueError("Ambiguous witness reading")
                        result[key] = readings[key], entry
    return result


def _adjacent(center, other, direction):
    """Require consecutive manuscript numbering in the same labeled section."""
    a, b = (entry["line"].get("lineNumber") or {} for entry in (center, other))
    return (center["manuscriptId"] == other["manuscriptId"]
            and bool(center["labels"]) and center["labels"] == other["labels"]
            and a.get("type") == b.get("type") == "LineNumber"
            and not a["suffixModifier"] and not b["suffixModifier"]
            and a["prefixModifier"] == b["prefixModifier"] and a["hasPrime"] == b["hasPrime"]
            and b["number"] == a["number"] + direction)


def _nearest(tokens, direction, count):
    """Keep intact units closest to the center, retaining breaks inside the slice."""
    result = []
    for token in tokens[::direction]:
        if not token and not result:
            continue
        result.append(token)
        count -= bool(token)
        if not count:
            return result[::direction]
    raise ValueError("Insufficient context")


def _window(pair, index):
    records, contexts = [], []
    for item in pair:
        key = item["chapter"], item["position"], item["witness"]
        row, center = index[key]
        if row.tokens != tuple(item["tokens"]) or row.group != item["group"]:
            raise ValueError("Center differs from frozen panel")
        records.append({"id": controls.blind_id(item), "chapter": row.tablet, "position": row.line,
                        "witness": row.witness, "group": row.group, "labels": center["labels"],
                        "printed": center["line"]["prefix"], "sides": {}})
        neighbors = {}
        for direction in (-1, 1):
            neighbor = index.get((row.tablet, row.line + direction, row.witness))
            if neighbor and _adjacent(center, neighbor[1], direction):
                if neighbor[0].group != row.group:
                    raise ValueError("Neighbor from a different manuscript group")
                neighbors[direction] = neighbor
        contexts.append(neighbors)
    for direction in (-1, 1):
        if not all(direction in context for context in contexts):
            continue
        sides = [context[direction] for context in contexts]
        count = min(MAX_SIDE, *(sum(map(bool, row.tokens)) for row, _ in sides))
        if count >= MIN_SIDE:
            for record, (row, entry) in zip(records, sides, strict=True):
                record["sides"][str(direction)] = {
                    "position": row.line, "printed": entry["line"]["prefix"],
                    "available": sum(map(bool, row.tokens)), "tokens": _nearest(row.tokens, direction, count),
                }
    return records


def prepare(directory):
    panels = _panels()
    chapters = {**dict(cp.positives()), **dict(cp.sources(directory))}
    for name, (_, _, _, sha) in ml.SOURCES.items():
        chapters[name] = ml._read(directory / f"ml_{name}.json", sha)
    index = _index(chapters, panels["transfer"]["blocked"])
    pairs = [{"panel": name, "pair": i, "items": _window(pair, index)}
             for name, data in panels.items() for i, pair in enumerate(data["pairs"], 1)]
    ids = [r["id"] for pair in pairs for r in pair["items"]]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate review ID across panels")
    return {"version": 1, "primary_sha256": ml.PRIMARY_HASH, "transfer_sha256": ml.PANEL_HASH,
            "stress_sha256": ml_stress.PANEL_HASH, "raw_sha256": panels["primary"]["raw_sha256"],
            "control_sha256": panels["primary"]["control_sha256"],
            "source_sha256": panels["transfer"]["source_sha256"], "pairs": pairs}


def load() -> dict[str, dict[int, tuple[str, ...]]]:
    """Return only the context readings for each blind ID, including empty windows."""
    expected = [controls.blind_id(r) for d in _panels().values() for pair in d["pairs"] for r in pair]
    data = ml._read(PANEL, PANEL_HASH)
    result = {item["id"]: {int(k): tuple(v["tokens"]) for k, v in item["sides"].items()}
              for pair in data["pairs"] for item in pair["items"]}
    if list(result) != expected:
        raise ValueError("Window IDs differ from the frozen panels")
    return result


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
        raise ValueError("Rebuilt windows differ from frozen context")
    print(f"{len(panel['pairs'])} panel pairs")


if __name__ == "__main__":
    main()
