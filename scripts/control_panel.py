"""Prepare a fixed, score-free line attribution panel from four eBL chapter displays."""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import assemble, witnesses
    from .benchmark import MIN_TOKENS
else:
    import assemble
    import witnesses
    from benchmark import MIN_TOKENS

PANEL = assemble.RAW_DIR.parent / "controls" / "panel.json"
PER_WORK = 16
GROUP_LIMIT = 4  # Gilgamesh readings per inferred manuscript group.
# Slug, L I entry, chapter, SHA-256 of the unmodified display response.
SOURCES = {
    "creation": (2, "VI", "e3b4f245719ebe649876d320623eb76d4b53bef916e67c5572a18af70b6fe2b1"),
    "erra": (5, "I", "b6bc066f72cbe8dd498a107618ad8ba6131784fd4fb6ac64764e7ae6ccc612c8"),
    "anzu": (10, "I", "3feeed3ffb9fb38b2c6dde229776672380fb1014616a156efd3800ff5032ae05"),
    "nergal": (6, "-", "63fe73051f2f4a1debdb587dc7317828efd14f137ecf1313805384c8bf5c4d91"),
}


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def held_out(group):
    return int(digest("gilgamesh-controls-v1/" + group), 16) % 3 == 2


def positives():
    return ((t, assemble.load_chapter("Standard Babylonian", t)) for t in assemble.SB_TABLETS)


def fingerprint():
    return {t: hashlib.sha256((assemble.RAW_DIR / f"Standard_Babylonian_{t}.json").read_bytes()).hexdigest()
            for t in assemble.SB_TABLETS}


def sources(folder):
    for slug, (index, name, sha) in SOURCES.items():
        raw = (folder / (slug + ".json")).read_bytes()
        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError(f"Source changed for {slug}. Review and version a new panel.")
        data = json.loads(raw)
        expected = {"genre": "L", "category": 1, "index": index}
        info = data["id"]
        if (info["textId"], info["stage"], info["name"]) != (expected, "Standard Babylonian", name):
            raise ValueError(f"Unexpected chapter for {slug}")
        yield slug, data


def parallel(line, indices):
    for variant in line["variants"]:
        for link in variant.get("parallelLines", []):
            text = link.get("text") or {}
            if (text.get("genre"), text.get("category")) == ("L", 1) and text.get("index") in indices:
                return True
    return False


def edition_ids(m):
    refs = m["references"] + [s["reference"] for s in m["oldSigla"]]
    return sorted({r["id"] for r in refs if r["type"] == "EDITION" and r.get("id")})


def eligible(rows, chapters, positive):
    crossed = {n for n, _, _ in SOURCES.values()} if positive else {4}
    excluded = {(t, i) for t, d in chapters.items() for i, line in enumerate(d["lines"], 1)
                if parallel(line, crossed)}
    info = {(t, witnesses._identity(m)[0]): m for t, d in chapters.items()
            for m in d["manuscripts"] if m["type"] == "Library"}
    for row in rows:
        if positive and not held_out(row.group):
            continue
        if (row.tablet, row.line) in excluded or sum(map(bool, row.tokens)) < MIN_TOKENS:
            continue
        m = info[row.tablet, row.witness]
        citations = edition_ids(m)
        if not citations:
            continue
        code = digest(f"v1/{row.tablet}/{row.line}/{row.witness}")[:12]
        yield {"id": code, "chapter": row.tablet, "position": row.line, "witness": row.witness,
               "group": row.group, "period": m["period"], "provenance": m["provenance"],
               "editions": citations, "tokens": list(row.tokens)}


def stratum(row):
    return row["period"], sum(map(bool, row["tokens"])), row["tokens"].count("")


def match(gilg, other):
    """Round robin across works. No scores, shared words or reference coverage enter selection."""
    buckets = defaultdict(list)
    for item in gilg:
        buckets[stratum(item)].append(item)
    controls = defaultdict(list)
    for item in other:
        controls[item["chapter"]].append(item)
    seen, texts, use, pairs = set(), set(), Counter(), []

    def available(row):
        return ((row["chapter"], row["position"]) not in seen
                and tuple(row["tokens"]) not in texts)

    for _ in range(PER_WORK):
        for work in SOURCES:
            options = sorted((y for y in controls[work] if available(y)),
                             key=lambda y: (use[y["group"]], y["id"]))
            for y in options:
                choices = [x for x in buckets[stratum(y)] if available(x)
                           and use[x["group"]] < GROUP_LIMIT and x["tokens"] != y["tokens"]]
                if not choices:
                    continue
                x = min(choices, key=lambda r: (use[r["group"]], r["provenance"] != y["provenance"], r["id"]))
                pairs.append([x, y])
                for r in (x, y):
                    seen.add((r["chapter"], r["position"]))
                    texts.add(tuple(r["tokens"]))
                    use[r["group"]] += 1
                break
            else:
                raise ValueError(f"Insufficient distinct matched rows for {work}")
    return pairs


def prepare(folder):
    main, controls = dict(positives()), dict(sources(folder))
    works = defaultdict(set)
    for name, chapter in {**main, **controls}.items():
        for m in chapter["manuscripts"]:
            works[witnesses._identity(m)[1]].add(name if name in SOURCES else "gilgamesh")
    blocked = sorted(k for k, v in works.items() if len(v) > 1)
    pos = witnesses.extract_readings(main.items(), blocked_bases=blocked)
    neg = witnesses.extract_readings(controls.items(), blocked_bases=blocked)
    pairs = match(eligible(pos, main, True), eligible(neg, controls, False))
    return {"version": 1, "raw_sha256": fingerprint(), "control_sha256": {k: s[2] for k, s in SOURCES.items()},
            "blocked": blocked, "pairs": pairs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Local folder with the four original display JSON files")
    parser.add_argument("--write", type=Path, help="Create a new panel instead of checking the frozen one")
    args = parser.parse_args()
    result = prepare(args.directory)
    if args.write:
        args.write.parent.mkdir(exist_ok=True, parents=True)
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif result != json.loads(PANEL.read_text(encoding="utf-8")):
        raise ValueError("Frozen panel differs from locally extracted readings")
    print(f"Verified {len(result['pairs'])} matched pairs")


if __name__ == "__main__":
    main()
