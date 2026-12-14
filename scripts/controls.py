"""Compare two fixed rankers on matched readings from five works. Operates offline."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

if __package__:
    from . import benchmark, control_panel as cp, reviews, witnesses
else:
    import benchmark
    import control_panel as cp
    import reviews
    import witnesses

BUDGET = 17
SHORTLIST = 100
NAMES = {"creation": "Poem of Creation VI", "erra": "Erra and Išum I",
         "anzu": "Anzû I", "nergal": "Nergal and Ereškigal"}
LINKS = {k: f"https://www.ebl.lmu.de/corpus/L/1/{index}/SB/{chapter}"
         for k, (index, chapter, _) in cp.SOURCES.items()}


def load_panel():
    raw = cp.PANEL.read_bytes()
    if hashlib.sha256(raw).hexdigest() != "15e0ebe91ee04f8cfce62fb035d0e3a1984d79a61e7d895eb7f39b1efaef4cfc":
        raise ValueError("Panel changed. Verify the edition sources before versioning a new study.")
    panel = json.loads(raw)
    if panel["version"] != 1 or panel["raw_sha256"] != cp.fingerprint():
        raise ValueError("The Gilgamesh reference files differ from the frozen study")
    if panel["control_sha256"] != {k: s[2] for k, s in cp.SOURCES.items()}:
        raise ValueError("The control sources differ from the frozen study")
    pairs = panel["pairs"]
    if Counter(y["chapter"] for x, y in pairs) != {k: cp.PER_WORK for k in cp.SOURCES}:
        raise ValueError("Unbalanced control works")
    rows = witnesses.extract_readings(cp.positives(), blocked_bases=panel["blocked"])
    held = {(r.tablet, r.line, r.witness): r for r in rows if cp.held_out(r.group)}
    refs = [r for r in rows if not cp.held_out(r.group)]
    check(pairs, held, refs)
    return pairs, refs


def check(pairs, held, refs):
    groups = {r.group for r in refs}
    counts = Counter()
    seen, ids, texts = set(), set(), set()
    for x, y in pairs:
        source = held.get((x["chapter"], x["position"], x["witness"]))
        if not source or (source.tokens, source.group) != (tuple(x["tokens"]), x["group"]):
            raise ValueError("Positive query differs from the held-out manuscript")
        if cp.stratum(x) != cp.stratum(y) or cp.stratum(x)[1] < benchmark.MIN_TOKENS:
            raise ValueError("Unmatched query pair")
        counts[x["group"]] += 1
        if counts[x["group"]] > cp.GROUP_LIMIT:
            raise ValueError("Too many readings from one Gilgamesh group")
        for row in (x, y):
            pos = row["chapter"], row["position"]
            tokens = tuple(row["tokens"])
            if row["group"] in groups or not row["editions"]:
                raise ValueError("Reference overlap or missing edition")
            if row["id"] in ids or pos in seen or tokens in texts:
                raise ValueError("Repeated query, location or reading")
            ids.add(row["id"])
            seen.add(pos)
            texts.add(tokens)


def blind_id(row):
    return cp.digest("review-v1/" + row["id"])[:16]


def packet(pairs):
    items = [{"id": blind_id(row), "tokens": row["tokens"]} for pair in pairs for row in pair]
    items.sort(key=lambda item: item["id"])
    study = cp.digest(json.dumps(items, sort_keys=True, ensure_ascii=False))[:16]
    return {"study": study, "items": items}


def html(data):
    template = Path(__file__).with_name("blind_review.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return template.replace("<!--REVIEW_DATA-->", payload)


def score(data, refs):
    """Neither known work, assigned location nor pair membership reaches the scorer."""
    index = benchmark.Index(refs, held_out="")
    result = {}
    for item in data["items"]:
        matches = index.search(item["tokens"])
        result[item["id"]] = {k: round(max(scores.values(), default=0), 12)
                              for k, scores in matches.items()}
    return result


def unblind(pairs, results, refs):
    sequences = {r.tokens for r in refs}
    records = []
    for i, (pos, neg) in enumerate(pairs, 1):
        for row, label in [(pos, True), (neg, False)]:
            key = blind_id(row)
            records.append(dict(row, id=key, positive=label, pair=i, control=neg["chapter"],
                                exact=tuple(row["tokens"]) in sequences, **results[key]))
    return records


def rank(records, method):
    # A second hash decouples score ties from pair selection and review order.
    return sorted(records, key=lambda r: (-r[method], cp.digest("tie-v1/" + r["id"])))


def hits(rows):
    return sum(r["positive"] for r in rows)


def budget_range(ordered, method, k):
    """Min/max positive yield and the expectation under a random boundary tie."""
    if not 1 <= k <= len(ordered):
        raise ValueError("Invalid review budget")
    cutoff = ordered[k - 1][method]
    above = [r for r in ordered if r[method] > cutoff]
    tied = [r for r in ordered if r[method] == cutoff]
    slots = k - len(above)
    yes = hits(tied)
    minimum = hits(above) + max(0, slots - (len(tied) - yes))
    maximum = hits(above) + min(slots, yes)
    return minimum, maximum, hits(above) + slots * yes / len(tied)


def paired(rows, method):
    """Count matched wins, ties and losses without relying on row order."""
    by_pair = {}
    for row in rows:
        by_pair.setdefault(row["pair"], {})[row["positive"]] = row[method]
    diffs = [p[True] - p[False] for p in by_pair.values()]
    wins, ties = sum(d > 0 for d in diffs), diffs.count(0)
    return wins, ties, len(diffs) - wins - ties


def write_key(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["review_id", "pair", "work", "display_row", "witness", "group", "period",
                      "provenance", "edition_ids", "chapter_url", "token_count", "gap_count", "exact_copy",
                      "overlap", "bm25", "overlap_rank", "bm25_rank", "bm25_rank_after_overlap100"])
        ranks = {m: {r["id"]: i for i, r in enumerate(rank(rows, m), 1)} for m in benchmark.METHODS}
        reranked = rank(rank(rows, "overlap")[:SHORTLIST], "bm25")
        cascade = {r["id"]: i for i, r in enumerate(reranked, 1)}
        for r in rows:
            t = r["chapter"]
            url = LINKS.get(t, f"https://www.ebl.lmu.de/corpus/L/1/4/SB/{t}")
            out.writerow([r["id"], r["pair"], NAMES.get(t, f"Gilgamesh {t}"), r["position"],
                          r["witness"], r["group"], r["period"], r["provenance"],
                          " | ".join(r["editions"]), url, *cp.stratum(r)[1:], r["exact"],
                          r["overlap"], r["bm25"], ranks["overlap"][r["id"]], ranks["bm25"][r["id"]],
                          cascade.get(r["id"], "")])


def group_deltas(rows):
    """Drop one entire control group and its matched positives at a time. No refitting."""
    neg_group = {r["pair"]: r["group"] for r in rows if not r["positive"]}
    for group in sorted(set(neg_group.values())):
        subset = [r for r in rows if neg_group[r["pair"]] != group]
        yield hits(rank(subset, "bm25")[:BUDGET]) - hits(rank(subset, "overlap")[:BUDGET])


def report(rows, refs, study):
    n = hits(rows)
    positives = [r for r in rows if r["positive"]]
    negatives = [r for r in rows if not r["positive"]]
    ref_locs = {(r.tablet, r.line) for r in refs}
    covered = {r["pair"] for r in positives if (r["chapter"], r["position"]) in ref_locs}
    group_counts = [len({r["group"] for r in subset}) for subset in (positives, negatives)]
    group_counts.append(len({r.group for r in refs}))
    exact = {r["pair"] for r in rows if r["exact"]}
    ordered_by = {m: rank(rows, m) for m in benchmark.METHODS}
    shortlist = ordered_by["overlap"][:SHORTLIST]
    deltas = list(group_deltas(rows))
    in_common = len({r["id"] for r in shortlist[:BUDGET]} &
                    {r["id"] for r in ordered_by["bm25"][:BUDGET]})
    rates = {}
    for m in benchmark.METHODS:
        wins, ties, _ = paired(rows, m)
        rates[m] = (wins + ties/2) / n
    lines = [
        "# Can we distinguish Gilgamesh from other narrative poems?", "",
        f"Study `{study}` · {n} matched pairs · Editorial attributions · No expert ratings used", "",
        f"**Keep both methods for now.** BM25 retrieved {hits(ordered_by['bm25'][:BUDGET])} "
        f"Gilgamesh readings in the first {BUDGET} and overlap retrieved {hits(shortlist[:BUDGET])}. "
        f"The matched win rates were {rates['bm25']:.1%} and {rates['overlap']:.1%}, respectively. "
        "Both methods performed better when another copy of the line was in the reference.", "",
        "Each method ranked the same anonymous readings by their strongest match anywhere in the "
        "Gilgamesh reference. The review budget is 17 individual readings. With equal numbers of "
        "positives and controls, random selection would yield 8.5 positives on average.", "",
        "| Method | Hits in 10 | Hits in 17 | Other works in 17 | Hits in 20 | Hits in 100 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    tie_notes = []
    for method, title in benchmark.METHODS.items():
        ordered = ordered_by[method]
        found = hits(ordered[:BUDGET])
        low, high, expected = budget_range(ordered, method, BUDGET)
        if low != high:
            tie_notes.append(f"{title} could yield {low}–{high} hits under ties (mean {expected:.2f}).")
        lines.append(f"| {title} | {hits(ordered[:10])} | {found} | {BUDGET-found} | "
                     f"{hits(ordered[:20])} | {hits(ordered[:SHORTLIST])} |")
    tie_text = " ".join(tie_notes) or "No boundary tie changes the counts at 17."
    lines.extend([
        "", f"The top 17 shared {in_common} readings. {tie_text} In an exploratory sensitivity analysis, "
        "removing each control manuscript group "
        f"and its paired positives in turn gave BM25 between {min(deltas)} and {max(deltas)} extra hits "
        f"at 17. The methods tied in {deltas.count(0)} of {len(deltas)} runs. These runs overlap and "
        "do not form a confidence interval.",
        "", "## Retrieval and reranking", "",
        f"Overlap kept **{hits(shortlist)} of {n}** Gilgamesh readings at a cutoff of {SHORTLIST} "
        f"({hits(shortlist)/n:.1%} recall). Random selection would keep 50 on average. "
        f"The remaining {n-hits(shortlist)} were unavailable to "
        "either reranker. The table uses the same fixed shortlist and a deterministic ID hash for ties.", "",
        "| On the overlap shortlist | Hits in 17 | Recall within shortlist | Recall across all positives |",
        "|---|---:|---:|---:|",
    ])
    for method, title in benchmark.METHODS.items():
        h = hits(rank(shortlist, method)[:BUDGET])
        lines.append(f"| {title} | {h} | {h/hits(shortlist):.1%} | {h/n:.1%} |")
    lines += [
        "", "## Matched pairs", "",
        "A win means the Gilgamesh reading scored above its matched control. Each cell gives "
        "wins / ties / losses, followed by the win rate with half credit for ties.", "",
        "| Comparison | Pairs | Overlap | BM25 |", "|---|---:|---:|---:|",
    ]
    groups = [("All", rows)] + [(title, [r for r in rows if r["control"] == slug])
                                for slug, title in NAMES.items()]
    groups.append(("Another copy at the positive position", [r for r in rows if r["pair"] in covered]))
    groups.append(("No other copy at the positive position", [r for r in rows if r["pair"] not in covered]))
    groups.append(("No exact reference copy", [r for r in rows if r["pair"] not in exact]))
    for title, subset in groups:
        if not subset:
            continue
        count = len(subset) // 2
        cells = []
        for method in benchmark.METHODS:
            w, t, loss = paired(subset, method)
            cells.append(f"{w} / {t} / {loss} · {(w + t/2)/count:.1%}")
        lines.append(f"| {title} | {count} | " + " | ".join(cells) + " |")
    lines += [
        "", "The last three rows are exploratory subsets of the same pairs. The coverage split uses "
        "the assigned tablet and display row only after scoring. An exact copy means an identical "
        "retained token and gap sequence anywhere in the reference.", "",
        "## Scope and limitations", "",
        f"- The queries come from {group_counts[0]} Gilgamesh groups and {group_counts[1]} comparison "
        f"groups. The reference contains {len(refs):,} readings from {group_counts[2]} other groups. "
        f"Only {len(covered)} of {n} positives have another reading at the assigned location. All count.",
        "- Each pair has the same period, retained token count and number of internal breaks. "
        "This is a proxy for damage. It does not match physical preservation.",
        "- Each query has a structured edition citation. The edition supplies the label independently "
        "of the rankers. Neither method has independent human confirmation. A positive here means "
        "an edition assigns a reading to Gilgamesh, even if the best match lands on another line.",
        "- Each of Anzû and Nergal contributes a single control manuscript group. Readings from "
        "one manuscript are dependent. Grouping by sigla and museum stems cannot resolve every join.",
        "- This is a balanced, exploratory comparison of lines from known works. The positive readings "
        "come from the same edition used in the earlier placement pilot. These numbers cannot predict "
        "precision in the Fragmentarium, validate the April screen or establish new identifications.",
        "- The rankers use distinct transliterated tokens and adjacent pairs. Overlap counts the share "
        "matched in a single reference reading. BM25 uses the same terms, with k1 = 1.2 and b = 0.75. "
        "No catalogue field, assigned location or proposed work reaches the scorer. "
        "This comparison uses the pilot rankers, separate from the April four-signal model.",
        "", "## Sources and reproduction", "",
        "The [eBL corpus](https://www.ebl.lmu.de/corpus/) supplies the editorial assignments. "
        "The April snapshot supplies [Gilgamesh](https://www.ebl.lmu.de/corpus/L/1/4) "
        "(A. R. George, ed.). The four comparison chapters were retrieved on 12 December 2026.", "",
    ]
    editors = ["A. C. Heinrich", "E. Jiménez", "A. C. Heinrich", "T. D. N. Mitto"]
    lines += [f"- [{title}]({LINKS[k]}) · {editor}, ed." for (k, title), editor in zip(NAMES.items(), editors)]
    lines += ["", "Run `python3 -B -S scripts/controls.py` from the repository root. "
              "The local panel and reference files suffice. Keep the unblinded key away from reviewers. "
              "The protocol and source fingerprints are in `data/controls/`. "
              "To check two independent exports, run "
              "`python3 -B -S scripts/controls.py --reviews first.json second.json`.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Save the blind review packet")
    parser.add_argument("--key", type=Path, help="Save the unblinded research key and predictions")
    parser.add_argument("--reviews", type=Path, nargs=2, help="Compare two reviewer exports only")
    args = parser.parse_args()
    pairs, refs = load_panel()
    data = packet(pairs)
    if args.reviews:
        if args.html or args.key or args.reviews[0].samefile(args.reviews[1]):
            parser.error("Supply two distinct exports without other options")
        print(reviews.compare(data, *(json.loads(p.read_text(encoding="utf-8")) for p in args.reviews)))
        return
    if args.html and args.key and args.html.resolve() == args.key.resolve():
        parser.error("The review packet and answer key need separate paths")
    if args.html:
        args.html.write_text(html(data), encoding="utf-8")
    rows = unblind(pairs, score(data, refs), refs)
    if args.key:
        write_key(args.key, rows)
    print(report(rows, refs, data["study"]), end="")


if __name__ == "__main__":
    main()
