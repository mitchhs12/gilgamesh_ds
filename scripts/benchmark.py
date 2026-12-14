"""Locate known Gilgamesh lines using only readings from other manuscript groups."""

import argparse
import json
import math
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path
from statistics import mean

if __package__:
    from .assemble import SB_TABLETS, process_tablet
    from .witnesses import Reading, load_readings
else:
    from assemble import SB_TABLETS, process_tablet
    from witnesses import Reading, load_readings

MIN_TOKENS = 6
METHODS = {"overlap": "Overlap", "bm25": "BM25"}


def mask_middle(tokens):
    """Hide the central third of retained tokens without joining across the cut."""
    size = sum(bool(t) for t in tokens)
    width = size // 3
    start = (size - width) // 2
    out = []
    i = 0
    for token in tokens:
        if token and not start <= i < start + width:
            out.append(token)
        elif out and out[-1]:
            out.append("")
        i += bool(token)
    return tuple(out)


def terms(tokens):
    """Index single readings and adjacent pairs. An empty token breaks a run."""
    previous = ""
    for token in tokens:
        if token:
            yield (token,)
            if previous:
                yield (previous, token)
        previous = token


class Index:
    """One reference fold. A document is one witness reading of one line."""

    def __init__(self, readings: list[Reading], held_out: str):
        self.locations = defaultdict(list)
        self.postings = defaultdict(list)
        lengths = {}
        for i, row in enumerate(readings):
            if row.group == held_out:
                continue
            counts = Counter(terms(row.tokens))
            if not counts:
                continue
            self.locations[row.tablet, row.line].append(i)
            lengths[i] = counts.total()
            for term, count in counts.items():
                self.postings[term].append((i, count))

        # Both term frequency and length count unigrams and bigrams.
        n = len(lengths)
        if n:
            avg = sum(lengths.values()) / n
            k1, b = 1.2, 0.75
            norm = {i: k1 * (1 - b + b * length / avg) for i, length in lengths.items()}
            for term, docs in self.postings.items():
                idf = math.log1p((n - len(docs) + 0.5) / (len(docs) + 0.5))
                self.postings[term] = [
                    (i, idf * (k1 + 1) * tf / (tf + norm[i])) for i, tf in docs
                ]

    def search(self, tokens):
        """Score every matching document. No target, catalogue or query ID is provided."""
        query = sorted(set(terms(tokens)))
        matches = defaultdict(int)
        bm25 = defaultdict(float)
        for term in query:
            for i, contribution in self.postings.get(term, ()):
                matches[i] += 1
                bm25[i] += contribution
        return {
            "overlap": {i: n / len(query) for i, n in matches.items()},
            "bm25": bm25,
        }


def rank_lines(readings, scores, target):
    """A location gets its best witness score. Evaluate ties at their worst rank."""
    best = {}
    for i, value in scores.items():
        row = readings[i]
        location = (row.tablet, row.line)
        score = round(value, 12)
        if score > 0 and (location not in best or score > best[location][1]):
            best[location] = (i, score)
    # The order within a tie affects the preview only.
    ranked = sorted(best.values(), key=lambda pair: (-pair[1], pair[0]))
    answer = best.get(target)
    first = last = None
    if answer:
        first = 1 + sum(score > answer[1] for _, score in ranked)
        last = sum(score >= answer[1] for _, score in ranked)
    return {"first": first, "rank": last, "top": ranked[:3], "answer": answer}


def evaluate(readings: list[Reading]):
    folds = defaultdict(list)
    for i, reading in enumerate(readings):
        if sum(bool(t) for t in reading.tokens) >= MIN_TOKENS:
            folds[reading.group].append(i)

    trials = []
    for group, queries in sorted(folds.items()):
        index = Index(readings, group)
        for i in queries:
            row = readings[i]
            location = (row.tablet, row.line)
            other = index.locations.get(location, ())
            exact = any(readings[j].tokens == row.tokens for j in other)
            for masked, tokens in [(False, row.tokens), (True, mask_middle(row.tokens))]:
                result = {
                    "query": i, "tokens": tokens, "masked": masked,
                    "covered": bool(other), "exact": exact,
                }
                for method, scores in index.search(tokens).items():
                    result[method] = rank_lines(readings, scores, location)
                trials.append(result)
    if not trials:
        raise ValueError("No eligible manuscript readings")
    return trials


def metrics(rows, method):
    ranks = [row[method]["rank"] for row in rows]
    if not ranks:
        raise ValueError("An empty subset has no retrieval metrics")
    return {
        "n": len(ranks),
        **{f"hit{k}": sum(r is not None and r <= k for r in ranks) for k in (1, 10, 20)},
        "mrr": mean(1 / r if r else 0 for r in ranks),
    }


def sensitivity(readings, rows, method):
    """Vary one choice at a time, keeping the individual predictions fixed."""
    groups = defaultdict(list)
    credits = []
    for row in rows:
        first, last = row[method]["first"], row[method]["rank"]
        group = readings[row["query"]].group
        groups[group].append(last is not None and last <= 10)
        # How much of the tie would fit in the first ten slots?
        slots = max(0, 11 - first) if first else 0
        credits.append(min(1, slots / (last - first + 1)) if last else 0)
    return mean(credits), mean(mean(hits) for hits in groups.values())


def report(readings, trials):
    observed = [r for r in trials if not r["masked"]]
    masked = [r for r in trials if r["masked"]]
    groups = {readings[r["query"]].group for r in observed}
    witnesses = {readings[r["query"]].witness for r in observed}
    covered = [r for r in observed if r["covered"]]
    lines = [
        "# Locating known lines of Gilgamesh", "",
        f"{len(observed):,} readings from {len(witnesses)} museum records in {len(groups)} "
        f"held-out groups met the {MIN_TOKENS}-token minimum. Another group supplied a reading "
        f"at the assigned position for {len(covered):,} queries ({len(covered)/len(observed):.1%}). "
        "The remaining queries count as misses in the full results.", "",
        "| Query set | Method | Queries | Hit@1 | Hit@10 | Hit@20 | MRR |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for name, subset in [
        ("All", observed), ("All, middle masked", masked),
        ("Covered", covered), ("Covered, middle masked", [r for r in masked if r["covered"]]),
        ("Covered, no exact copy", [r for r in covered if not r["exact"]]),
    ]:
        if not subset:
            continue
        for method, title in METHODS.items():
            m = metrics(subset, method)
            hits = " | ".join(f"{m[f'hit{k}']:,} ({m[f'hit{k}']/m['n']:.1%})" for k in (1, 10, 20))
            lines.append(f"| {name} | {title} | {m['n']:,} | {hits} | {m['mrr']:.3f} |")
    lines += [
        "", "## Sensitivity of Hit@10", "",
        "Random tie order gives a tied target fractional credit for the slots available. "
        "Equal group weighting keeps the original tie rule and averages rates across query groups.",
        "", "| Query set | Method | Expected under random ties | Equal group weight |",
        "|---|---|---:|---:|",
    ]
    for name, subset in [("All", observed), ("All, middle masked", masked)]:
        for method, title in METHODS.items():
            random_ties, balanced = sensitivity(readings, subset, method)
            lines.append(f"| {name} | {title} | {random_ties:.1%} | {balanced:.1%} |")
    return "\n".join(lines + [
        "", "Hit@k counts queries whose assigned line is among the first k positions. "
        "MRR averages reciprocal rank. Ties use the last tied rank. Absent or zero-score "
        "targets receive zero. Each query counts once per condition, so prolific witnesses "
        "contribute more in the main table. The masked condition hides the central third of retained readings. "
        "The no-exact-copy subset excludes queries with an identical token and gap sequence at the assigned "
        "position in the reference set.",
        "", "These are editorial line assignments within the twelve Standard Babylonian tablets. "
        "This pilot cannot measure identification of unknown fragments, false positives against "
        "other works, or the accuracy of the April screen. The two rankers here use transliteration "
        "tokens and differ from the original sign matcher.", "",
        "## Reproduce the pilot", "",
        "Run `python3 -B -S scripts/benchmark.py` in the project root. Add "
        "`--json trials.json` to save individual rankings or `--html passages.html` for the viewer.",
        "", "Each query is one manuscript reading of one display row. The program groups museum-number "
        "stems across tablets and groups related sigla within each tablet by provenance, period, type and "
        "numeric stem. These groups approximate possible joins. The program uses library records and excludes "
        "K.7224 because the edition marks its placement as provisional. Duplicate witness rows are excluded.",
        "", "The index omits the entire query group. Only intact, unflagged readings and logograms "
        "enter the index. The edition's composite, translations and catalogue fields contribute no terms. "
        "Both methods use the same case-sensitive tokens and adjacent pairs, breaking at gaps. Overlap "
        "measures the share of distinct query terms found. BM25 uses k1 = 1.2 and b = 0.75, counting each "
        "query term once. Each position takes the best score among its reference readings. "
        "Scores are rounded to 12 decimals before comparing ties.",
        "", "The saved edition supplies the line assignments. Repeated formulae can fit other positions, "
        "and editorial readings can reflect knowledge of parallel texts. These are descriptive results "
        "on dependent readings, not independent expert judgments.",
    ]) + "\n"


def render_html(readings, trials):
    # Display text is loaded after scoring and never enters the index.
    data = {
        "tablets": {name: process_tablet(name)["lines"] for name in SB_TABLETS},
        "readings": [asdict(r) for r in readings], "trials": trials,
        "minimum": MIN_TOKENS,
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = Path(__file__).with_name("passages.html").read_text(encoding="utf-8")
    return template.replace("<!--BENCHMARK_DATA-->", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Write a standalone passage explorer")
    parser.add_argument("--json", type=Path, help="Write all trials and reference readings")
    args = parser.parse_args()
    readings = load_readings()
    trials = evaluate(readings)
    print(report(readings, trials), end="")
    if args.json:
        payload = {"readings": [asdict(r) for r in readings], "trials": trials}
        args.json.write_text(json.dumps(payload, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.html:
        args.html.write_text(render_html(readings, trials), encoding="utf-8")


if __name__ == "__main__":
    main()
