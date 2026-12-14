"""Build the offline training negatives and secondary matched reading panel."""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path

if __package__:
    from . import control_panel as cp, witnesses
else:
    import control_panel as cp
    import witnesses

PANEL = cp.PANEL.parents[1] / "ml" / "panel.json"
PRIMARY_HASH = "15e0ebe91ee04f8cfce62fb035d0e3a1984d79a61e7d895eb7f39b1efaef4cfc"
PANEL_HASH = "8da428c711b53db93ae8c3df61e54b0754cc84ad161677b60b34e1f1bdbc594a"
TRAIN = ("etana", "ludlul", "nippur")
TEST = ("ishtar", "cuth")
# eBL L category, index, Standard Babylonian chapter, SHA-256 of the display.
SOURCES = {
    "etana": (1, 9, "II", "4da650f7ed2742d06772cd63a86ada799b7d49f23fead12589347796f1fad2af"),
    "ludlul": (2, 2, "I", "0f955e5fa4e169ba288575093dccd6ee7037f63c1feeb67abb3fd96c4fa2d936"),
    "nippur": (1, 11, "-", "0c9408c3e2f926b3abc7ffddba0c4f8b7efd252153e3ae67413a31ca8fac3da2"),
    "ishtar": (1, 8, "-", "6a8e0e96b70f786c89ca5d83bd72f50cac5cd8efa0490685f4d92a6123294055"),
    "cuth": (1, 12, "-", "f0d60e78b3b3420a02841a82a9473372208f5aebdeda324c1295ff81ef7fcd21"),
}


def _read(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 for {path.name}")
    return json.loads(raw)


def _primary():
    panel = _read(cp.PANEL, PRIMARY_HASH)
    if cp.fingerprint() != panel["raw_sha256"]:
        raise ValueError("Gilgamesh displays differ from the primary study")
    return panel


def _singletons(rows):
    """One inferred group supplies any retained reading before quarantine or splitting."""
    groups = defaultdict(set)
    for r in rows:
        groups[r.tablet, r.line].add(r.group)
    return {k for k, v in groups.items() if len(v) == 1}


def _crossed(chapters):
    """Omit both ends of cross-class links, even when only one edition lists them."""
    gilg = ("L", 1, 4)

    def work(text):
        return text.get("genre"), text.get("category"), text.get("index")

    ids = {t: work(d["id"]["textId"]) for t, d in chapters.items()}
    works = set(ids.values())
    exclude = set()
    for t, d in chapters.items():
        for i, line in enumerate(d["lines"], 1):
            for link in (p for v in line["variants"] for p in v["parallelLines"]):
                target = work(link.get("text") or {})
                if target not in works or (ids[t] == gilg) == (target == gilg):
                    continue
                exclude.add((t, i))
                chapter = link.get("chapter") or {}
                if chapter.get("stage") not in (None, "Standard Babylonian"):
                    continue
                number = link["lineNumber"]
                first = number.get("start", number)["number"]
                last = number.get("end", number)["number"]
                # Match display rows by printed number, conservatively including
                # variants with the same number but different prime or suffix.
                for u, other in chapters.items():
                    if ids[u] == target and chapter.get("name") in (None, other["id"]["name"]):
                        for j, candidate in enumerate(other["lines"], 1):
                            n = candidate["number"]
                            if first <= n.get("start", n)["number"] <= last:
                                exclude.add((u, j))
    return exclude


def _position(row):
    return row["chapter"], row["position"]


def _match(positive, negative, singles):
    """Round robin across works, preferring singletons and spreading group use."""
    strata = defaultdict(list)
    for x in positive:
        strata[cp.stratum(x)].append(x)
    options = defaultdict(list)
    for y in negative:
        for x in strata[cp.stratum(y)]:
            if x["tokens"] != y["tokens"]:
                options[y["chapter"]].append((x, y))
    use, seen, texts, pairs = Counter(), set(), set(), []

    def priority(pair):
        x, y = pair
        return (_position(x) not in singles, use[y["group"]], use[x["group"]],
                x["provenance"] != y["provenance"], y["id"], x["id"])

    for _ in range(cp.PER_WORK):
        for work in TEST:
            choices = [(x, y) for x, y in options[work] if use[x["group"]] < cp.GROUP_LIMIT
                       and all(_position(r) not in seen and tuple(r["tokens"]) not in texts
                               for r in (x, y))]
            if not choices:
                raise ValueError(f"Insufficient matched controls for {work}")
            pair = min(choices, key=priority)
            for r in pair:
                seen.add(_position(r))
                texts.add(tuple(r["tokens"]))
                use[r["group"]] += 1
            pairs.append(list(pair))
    return pairs


def _training(rows, exclude, forbidden):
    """Select one longest eligible reading per position, then deduplicate texts."""
    longest = {}
    for r in rows:
        pos = r.tablet, r.line
        n = sum(map(bool, r.tokens))
        if r.tablet in TRAIN and n >= cp.MIN_TOKENS and pos not in exclude and r.tokens not in forbidden:
            key = (-n, r.witness)
            if pos not in longest or key < longest[pos][0]:
                longest[pos] = key, r
    seen = set()
    for pos in sorted(longest):
        row = longest[pos][1]
        if row.tokens not in seen:
            seen.add(row.tokens)
            yield row


def prepare(directory):
    original = _primary()
    main, controls = dict(cp.positives()), dict(cp.sources(directory))
    new = {}
    for name, (category, index, chapter, sha) in SOURCES.items():
        d = _read(directory / f"ml_{name}.json", sha)
        info = d["id"]
        expected = {"genre": "L", "category": category, "index": index}
        if (info["textId"], info["stage"], info["name"]) != (expected, "Standard Babylonian", chapter):
            raise ValueError(f"Unexpected display for {name}")
        new[name] = d
    chapters = {**main, **controls, **new}
    works = defaultdict(set)
    for name, d in chapters.items():
        for m in d["manuscripts"]:
            works[witnesses._identity(m)[1]].add("gilgamesh" if name in main else name)
    blocked = sorted(stem for stem, names in works.items() if len(names) > 1)
    excluded = _crossed(chapters)
    singles = _singletons(witnesses.extract_readings(main.items()))
    gilg = witnesses.extract_readings(main.items(), blocked_bases=blocked)
    extra = witnesses.extract_readings(new.items(), blocked_bases=blocked)
    original_controls = witnesses.extract_readings(controls.items(), blocked_bases=blocked)
    intact = {(r.tablet, r.line, r.witness) for r in gilg + original_controls}
    if any((r["chapter"], r["position"], r["witness"]) not in intact
           for pair in original["pairs"] for r in pair):
        raise ValueError("Expanded quarantine would invalidate a primary test reading")
    refs = [r for r in gilg if not cp.held_out(r.group)]
    primary = [r for pair in original["pairs"] for r in pair]
    excluded.update(_position(r) for r in primary)
    excluded.update((r.tablet, r.line) for r in refs)
    forbidden = {tuple(r["tokens"]) for r in primary} | {r.tokens for r in refs}

    def available(r):
        return _position(r) not in excluded and tuple(r["tokens"]) not in forbidden

    positive = (r for r in cp.eligible(gilg, main, True) if available(r))
    negative = (r for r in cp.eligible(extra, new, False) if r["chapter"] in TEST and available(r))
    pairs = _match(positive, negative, singles)
    forbidden.update(tuple(r["tokens"]) for pair in pairs for r in pair)
    train = list(_training(extra, excluded, forbidden))
    test_groups = {r["group"] for pair in original["pairs"] + pairs for r in pair}
    if test_groups & {r.group for r in train + refs} or {r.tablet for r in train} != set(TRAIN):
        raise ValueError("Training group leakage or missing work")
    return {"version": 1, "primary_sha256": PRIMARY_HASH, "raw_sha256": original["raw_sha256"],
            "control_sha256": original["control_sha256"], "source_sha256": {k: x[3] for k, x in SOURCES.items()},
            "blocked": blocked, "negatives": [dict(asdict(r), tokens=list(r.tokens)) for r in train],
            "pairs": pairs}


def load():
    """Return training negatives, secondary test pairs and full-library singleton positions."""
    _primary()
    data = _read(PANEL, PANEL_HASH)
    train = [witnesses.Reading(**dict(row, tokens=tuple(row["tokens"]))) for row in data["negatives"]]
    return train, data["pairs"], _singletons(witnesses.load_readings())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="The nine local chapter displays")
    parser.add_argument("--write", type=Path, help="Create a new panel instead of checking the frozen one")
    args = parser.parse_args()
    panel = prepare(args.directory)
    if args.write:
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(panel, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif panel != _read(PANEL, PANEL_HASH):
        raise ValueError("Frozen data differ from the rebuilt panel")
    print(f"{len(panel['negatives'])} training negatives and {len(panel['pairs'])} secondary pairs")


if __name__ == "__main__":
    main()
