"""Translate only retained SB witness readings into row-verified eBL sign codes."""

import json
from collections import defaultdict
from dataclasses import replace
from itertools import groupby
from pathlib import Path

if __package__:
    from . import control_panel, witnesses
else:
    import control_panel
    import witnesses


def _line_pairs(name, display, chapter):
    """Pair each witness separately, preserving its complete ordered TextLine stream."""
    manuscripts = {m["id"]: m for m in display["manuscripts"] if m["type"] == "Library"}
    rows = defaultdict(list)
    for i, line in enumerate(display["lines"], 1):
        for variant in line["variants"]:
            for entry in variant["manuscripts"]:
                if entry["line"]["type"] == "TextLine":
                    rows[entry["manuscriptId"]].append((i, entry["line"]["content"]))
    for manuscript, signs in zip(chapter["manuscripts"], chapter["signs"], strict=True):
        if manuscript["type"] != "Library":
            continue
        mid = manuscript["id"]
        fid = witnesses._identity(manuscript)[0]
        if mid not in manuscripts or witnesses._identity(manuscripts.pop(mid))[0] != fid:
            raise ValueError(f"Manuscript mismatch for {name} {fid}")
        extra = sum(manuscript[k]["numberOfLines"] for k in ("colophon", "unplacedLines"))
        # Empty or X-only rows carry positional information.
        lines = signs.split("\n") if signs else []
        if len(lines) != len(rows[mid]) + extra:
            raise ValueError(f"Sign row count mismatch for {name} {fid}")
        for (pos, content), codes in zip(rows[mid], lines[:len(rows[mid])], strict=True):
            yield (name, pos, fid), content, tuple(codes.split())
    if manuscripts:
        raise ValueError(f"Missing library manuscripts on {name}")


def _slots(parts):
    """Alignment keys, including placeholders. Only witnesses._tokens can emit readings."""
    for part in parts:
        typ = part["type"]
        if typ in ("Reading", "Logogram"):
            yield part["cleanValue"]
        elif typ in ("Number", "Divider"):
            yield typ + ":" + part["cleanValue"]
        elif typ == "UnclearSign":
            yield "X"
        elif typ == "Variant":
            yield ""
        elif "parts" in part:
            yield from _slots(part["parts"])


def _concordance(pairs):
    """Infer exact identifier sequences; never impute by frequency or majority vote."""
    equations = []
    options = defaultdict(set)
    for _, content, codes in pairs:
        # Omitted and erased material can invalidate a one-slot/one-code alignment.
        if any("<" in word["value"] or "°" in word["value"] for word in content):
            continue
        slots = tuple(_slots(content))
        if not slots or len(slots) > len(codes):
            continue
        if len(slots) == len(codes):
            if any((s == "X") != (c == "X") for s, c in zip(slots, codes)):
                continue
            for key, code in zip(slots, codes):
                if key:
                    options[key].add((code,))
        else:
            equations.append((slots, codes))
    known = {k: next(iter(v)) for k, v in options.items() if len(v) == 1}
    conflicts = set(options) - set(known)

    # One sign may encode several IDs. Solve only rows with a single remaining
    # unknown, an exact prefix and suffix, and no competing explanation.
    while True:
        proposals = defaultdict(set)
        for slots, codes in equations:
            missing = [i for i, k in enumerate(slots) if k not in known]
            if len(missing) != 1:
                continue
            i = missing[0]
            key = slots[i]
            if not key or key in conflicts:
                continue
            left = tuple(c for k in slots[:i] for c in known[k])
            right = tuple(c for k in slots[i + 1:] for c in known[k])
            end = len(codes) - len(right)
            if len(left) < end and codes[:len(left)] == left and codes[end:] == right:
                proposals[key].add(codes[len(left):end])
        additions = {k: next(iter(v)) for k, v in proposals.items() if len(v) == 1}
        if not additions:
            return known
        conflicts.update(set(proposals) - set(additions))
        known.update(additions)


def _translate(tokens, known, codes):
    """Every contiguous run must occur in the same witness row, in order."""
    result, pos = [], 0
    units = (known.get(t, ()) if t else () for t in tokens)
    for present, group in groupby(units, key=bool):
        if not present:
            continue
        run = tuple(c for unit in group for c in unit)
        if any(c == "X" or "/" in c for c in run):
            return ()
        start = next((i for i in range(pos, len(codes) - len(run) + 1)
                      if codes[i:i + len(run)] == run), None)
        if start is None:
            return ()
        if result:
            result.append("")
        result.extend(run)
        pos = start + len(run)
    return tuple(result)


def load(path) -> list[witnesses.Reading]:
    """Read a public corpus/all-signs snapshot and the local twelve SB displays."""
    chapters = {}
    for row in json.loads(Path(path).read_bytes()):
        if (row["textId"] == {"genre": "L", "category": 1, "index": 4}
                and row["stage"] == "Standard Babylonian"):
            if row["name"] in chapters:
                raise ValueError("Duplicate Gilgamesh chapter in sign snapshot")
            chapters[row["name"]] = row
    displays = dict(control_panel.positives())
    if chapters.keys() != displays.keys():
        raise ValueError("Gilgamesh tablet inventory differs from display snapshot")
    pairs = [pair for t, display in displays.items() for pair in _line_pairs(t, display, chapters[t])]
    known = _concordance(pairs)
    by_row = {key: codes for key, _, codes in pairs}
    result = []
    for reading in witnesses.extract_readings(displays.items()):
        codes = by_row[reading.tablet, reading.line, reading.witness]
        translated = _translate(reading.tokens, known, codes)
        if translated:
            result.append(replace(reading, tokens=translated))
    return result
