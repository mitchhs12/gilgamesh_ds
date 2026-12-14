"""Train and evaluate a text-only ranker on fixed Gilgamesh attribution panels."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np

if __package__:
    from . import benchmark, control_panel, controls, learned_ranker as lr, ml_data, ml_stress
else:
    import benchmark
    import control_panel
    import controls
    import learned_ranker as lr
    import ml_data
    import ml_stress

WORKS = {**controls.NAMES, "ishtar": "Descent of Ištar", "cuth": "Cuthaean Legend"}
K = controls.BUDGET


def sb_parallels():
    """Positions explicitly pointing to another SB Gilgamesh line, including cf. links."""
    for name, source in control_panel.positives():
        for pos, line in enumerate(source["lines"], 1):
            links = (link for v in line["variants"] for link in v.get("parallelLines", ()))
            if any(link.get("text") == {"genre": "L", "category": 1, "index": 4}
                   and (link.get("chapter") or {}).get("stage") == "Standard Babylonian"
                   for link in links):
                yield name, pos


def ablations(refs, negatives):
    """Isolate the contextual features after the main experiment. Never enter the ranker."""
    positive = [r.tokens for r in lr.representatives(refs)]
    negative = [r.tokens for r in negatives]
    return {mode: lr.ContextModel(positive, negative, representation=mode)
            for mode in ("signs", "pooled")}


def evaluate(model, pairs, refs, singles, parallels, probes):
    blind = controls.packet(pairs)
    queries = [tuple(item["tokens"]) for item in blind["items"]]
    predictions = model.predict(queries)
    for key, probe in probes.items():
        for result, value in zip(predictions, probe.predict(queries), strict=True):
            result[key] = round(float(value), 12)
    scores = dict(zip([r["id"] for r in blind["items"]], predictions, strict=True))
    # Fail immediately if the previous experiment's ranking features have changed.
    for key, baseline in controls.score(blind, refs).items():
        if any(scores[key][m] != value for m, value in baseline.items()):
            raise ValueError("Baseline replay mismatch")
    rows = controls.unblind(pairs, scores, refs)
    indexed = {lr.location(r) for r in refs}
    for row in rows:
        p, n = pairs[row["pair"] - 1]
        location = p["chapter"], p["position"]
        row.update(uncovered=location not in indexed, singleton=location in singles,
                   parallel=location in parallels, positive_group=p["group"], negative_group=n["group"])
    return rows


def only(rows, field):
    return [r for r in rows if r[field]]


def strict(rows):
    exact = {r["pair"] for r in rows if r["exact"]}
    return [r for r in rows if r["singleton"] and not r["parallel"] and r["pair"] not in exact]


def panels():
    original, refs = controls.load_panel()
    negatives, extra, singles = ml_data.load()
    all_queries = [r for p in original + extra for r in p]
    if {r["group"] for r in all_queries} & {r.group for r in refs + negatives}:
        raise ValueError("Test manuscript entered the training data")
    model = lr.LearnedRanker(refs, negatives)
    parallels = set(sb_parallels())
    probes = ablations(refs, negatives)
    first, second = [evaluate(model, p, refs, singles, parallels, probes) for p in (original, extra)]
    hard = only(first, "uncovered")
    if len(hard) != 84 or len(second) != 64 or not all(r["uncovered"] for r in second):
        raise ValueError("Reference coverage changed")
    return model, first, hard, second


def rate(rows, method):
    w, t, losses = controls.paired(rows, method)
    return (w + 0.5 * t) / (w + t + losses)


def at_k(rows, method, k=K):
    return controls.hits(controls.rank(rows, method)[:k])


def omit_one(rows, baseline, field):
    """Keep the fit fixed and remove each query group and its paired counterparts."""
    deltas = []
    for name in sorted({r[field] for r in rows}):
        subset = [r for r in rows if r[field] != name]
        deltas.append(rate(subset, "ranker") - rate(subset, baseline))
    return min(deltas), max(deltas)


def paired_resampling(rows, baseline, method="ranker", seed=20261212, draws=5000):
    """Crossed group bootstrap for descriptive sensitivity of paired win differences."""
    order = sorted(rows, key=lambda r: (r["pair"], not r["positive"]))
    pos, neg = order[::2], order[1::2]

    def credit(m):
        return np.array([0.5 + 0.5 * np.sign(x[m] - y[m]) for x, y in zip(pos, neg)])

    rng = np.random.default_rng(seed)
    weights = np.ones((draws, len(pos)))
    for side in (pos, neg):
        groups, index = np.unique([r["group"] for r in side], return_inverse=True)
        k = len(groups)
        weights *= rng.multinomial(k, np.full(k, 1 / k), size=draws)[:, index]
    weights = weights[weights.sum(axis=1) > 0]
    diffs = credit(method) - credit(baseline)
    dist = (weights * diffs).sum(axis=1) / weights.sum(axis=1)
    return np.quantile(dist, (0.025, 0.975))


def stress_folds(pairs, refs):
    """Allocate entire positive groups to three balanced outer folds without looking at scores."""
    group_sizes = Counter(x["group"] for x, _ in pairs)
    loads = [0, 0, 0]
    assigned = {}
    for group in sorted(group_sizes, key=lambda g: (-group_sizes[g], g)):
        fold = loads.index(min(loads))
        assigned[group] = fold
        loads[fold] += group_sizes[group]
    for fold in range(len(loads)):
        held = [(i, pair) for i, pair in enumerate(pairs, 1) if assigned[pair[0]["group"]] == fold]
        train = [r for r in refs if assigned.get(r.group) != fold]
        yield fold + 1, train, held


def stress_test():
    """Fresh fits on smaller indexes. Only compare scores *within* a matched pair."""
    _, refs = controls.load_panel()
    negatives, _, singles = ml_data.load()
    pairs = ml_stress.load()
    parallels = set(sb_parallels())
    rows = []
    for fold, train, held in stress_folds(pairs, refs):
        numbers, samples = zip(*held)
        query_groups = {r["group"] for p in samples for r in p}
        query_texts = {tuple(r["tokens"]) for p in samples for r in p}
        if any(r.group in query_groups or r.tokens in query_texts for r in train + negatives):
            raise ValueError("A stress query or its manuscript leaked into training")
        model = lr.LearnedRanker(train, negatives)
        predictions = evaluate(model, samples, train, singles, parallels, ablations(train, negatives))
        for row in predictions:
            row.update(pair=numbers[row["pair"] - 1], fold=fold)
        rows.extend(predictions)
    if not all(r["uncovered"] for r in rows) or len(strict(rows)) != len(rows):
        raise ValueError("Stress test contains a covered, repeated or linked line")
    return sorted(rows, key=lambda r: (r["pair"], not r["positive"]))


def export_rows(original, secondary, stress):
    return [dict(row, panel=name) for name, rows in
            [("original", original), ("transfer", secondary), ("stress", stress)] for row in rows]


def write_predictions(path, rows):
    """One row per anonymous reading, unblinded after scoring. No raw input text."""
    fields = ["panel", "fold", "id", "pair", "positive", "chapter", "position", "witness", "group",
              "control", "uncovered", "singleton", "parallel", "exact", *lr.METHODS, "signs", "pooled"]
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        out.writeheader()
        out.writerows(rows)


def render_html(rows):
    template = Path(__file__).with_name("ml_explorer.html").read_text(encoding="utf-8")
    payload = json.dumps({"rows": rows}, ensure_ascii=False, separators=(",", ":"))
    return template.replace("<!--ML_DATA-->", payload.replace("<", "\\u003c"))


def breakdown(rows):
    """Matched win rates. Both rows of each pair must be present."""
    return " | ".join(f"{rate(rows, k):.1%}" for k in lr.METHODS)


def point_range(bounds):
    low, high = bounds
    return f"{100*low:+.1f} to {100*high:+.1f}"


def report(model, original, hard, second, stress):
    cutoff = controls.rank(original, "overlap")[:controls.SHORTLIST]
    earlier = max(at_k(original, m) for m in benchmark.METHODS)
    better = all(rate(rows, "ranker") > max(rate(rows, m) for m in benchmark.METHODS)
                 for rows in (hard, second)) and at_k(original, "ranker") >= earlier
    singles = only(hard, "singleton")
    result = [
        "# Can a model recognize Gilgamesh when the reference lacks the line?", "",
        f"The learned ranker won **{controls.paired(hard, 'ranker')[0]} of {len(hard)//2}** "
        "original comparisons without a reference at the assigned position. It won "
        f"**{controls.paired(second, 'ranker')[0]} of {len(second)//2}** comparisons with two other works. "
        f"The exploratory improvement criterion was {'met' if better else 'not met'}.", "",
        "**Keep the current search unchanged.** When whole manuscript groups were rotated out in an "
        f"additional {len(stress)//2}-pair experiment, the learned ranker scored {rate(stress,'ranker'):.1%} "
        f"against {rate(stress,'overlap'):.1%} for overlap. The resampling ranges allow for no improvement. "
        "Some lines missing from the index have another retained reading in the edition. The single-group "
        "results address that distinction.",
        "", "## Matched attribution", "",
        "Each pair contains a Gilgamesh reading and a control from a different work with the same "
        "manuscript period, readable length and number of internal breaks. A win means assigning a higher "
        "score to Gilgamesh. Ties count as half. Chance is 50%. Labels come from eBL editions. "
        "They have not been independently adjudicated for this experiment.", "",
        "| Panel | Pairs | " + " | ".join(lr.METHODS.values()) + " |", "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, rows in [
        ("Original, absent from index", hard), ("↳ One contributing group", singles),
        ("↳ Also no listed SB parallel or exact copy", strict(singles)),
        ("New positions and control works", second), ("↳ Also no listed SB parallel or exact copy", strict(second)),
        ("Additional group holdouts", stress), ("Original, all positions", original),
    ]:
        if rows:
            result.append(f"| {name} | {len(rows)//2} | {breakdown(rows)} |")

    result.extend([
        "", "Indented rows are subsets. SB means Standard Babylonian. The single-group check counts groups "
        "with retained library readings before the split. The narrower check excludes outgoing SB Gilgamesh "
        "links, including tentative ones, and exact token sequences anywhere in the reference. "
        "These digital filters cannot establish whether another physical copy survives.",
        "", "## A budget of 17 reviews", "",
        "These are counts of Gilgamesh readings returned, with each individual reading taking one slot. "
        "The first two columns describe restricted pools selected using known assignments and are diagnostic "
        "only. For the last two columns, the unrestricted input contains 64 positives among 128 readings.",
        "", "| Method | Original 84 | New 64 | Full 128 | After overlap top 100 |",
        "|---|---:|---:|---:|---:|",
    ])
    for key, title in lr.METHODS.items():
        cells = " | ".join(str(at_k(rows, key)) for rows in (hard, second, original, cutoff))
        result.append(f"| {title} | {cells} |")
    lo, hi, expected = controls.budget_range(controls.rank(hard, "overlap"), "overlap", K)
    result += [
        "", f"The fixed first pass retained {controls.hits(cutoff)} of 64 positives. Reranking cannot "
        "recover the rest. Ties use the earlier study’s ID hash. In the original 84, overlap can give "
        f"{lo}–{hi} hits at 17 depending on ties (random-order mean {expected:.1f}). "
        "Scores from the additional group holdouts are comparable within pairs only.",
        "", "## How stable is the difference?", "",
        "Differences below are learned ranker minus baseline in percentage points of paired wins. "
        "The first two ranges omit one query group and all its pairs at a time. The last range gives "
        "the middle 95% of 5,000 resamples of positive and control groups, sampled independently with "
        "replacement. Each pair receives the product of the two group counts. Empty draws are omitted. "
        "The fit stays fixed. These ranges describe sensitivity to the sample. They do not capture "
        "all uncertainty from training or from selecting works.", "",
        "| Panel | Baseline | Difference | Omit one positive group | Omit one control group | Resampled range |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for panel, rows in [("Original 42", hard), ("New 32", second), ("Additional holdouts", stress)]:
        for baseline in benchmark.METHODS:
            delta = 100 * (rate(rows, "ranker") - rate(rows, baseline))
            pos = omit_one(rows, baseline, "positive_group")
            neg = omit_one(rows, baseline, "negative_group")
            boot = paired_resampling(rows, baseline)
            result.append(f"| {panel} | {lr.METHODS[baseline]} | {delta:+.1f} | {point_range(pos)} | "
                          f"{point_range(neg)} | {point_range(boot)} |")

    result += [
        "", "## Do neighboring signs help?", "",
        "This follow-up isolates what the context model learns. All three versions "
        "use the same rows and ridge regression. The first counts individual signs. The second pools "
        "vectors learned from neighboring signs in training. The last also models nearby pairs within "
        "the query. The final column resamples the context model’s win-rate difference from sign counts "
        "in percentage points. This comparison was added after observing the main results.", "",
        "| Panel | Pairs | Sign counts | Pooled vectors | Full context | Resampled difference |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for name, rows in [("Original, absent from index", hard), ("↳ One contributing group", singles),
                       ("New positions", second),
                       ("Additional holdouts", stress)]:
        rates_text = " | ".join(f"{rate(rows, m):.1%}" for m in ("signs", "pooled", "context"))
        limits = paired_resampling(rows, "signs", method="context")
        result.append(f"| {name} | {len(rows)//2} | {rates_text} | {point_range(limits)} |")
    result += [
        "", f"Pooled vectors won {controls.paired(stress, 'pooled')[0]} of {len(stress)//2} "
        "additional holdout pairs. This makes them worth testing on fresh data. Performance on "
        "matched pairs does not guarantee a better reading list. The pooled model returned "
        f"{at_k(original, 'pooled')} positives among the top 17 of the full original panel, compared "
        f"with {at_k(original, 'ranker')} for the learned ranker. The pooled variant was added after "
        "the main comparison, so its apparent advantage needs a new test.",
        "", "## Performance by comparison work", "",
        "The first four works come from the original 42 pairs. The last two are the new 32 pairs. "
        "The additional group holdouts are excluded here.", "",
        "| Work | Pairs | " + " | ".join(lr.METHODS.values()) + " |", "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for slug, title in WORKS.items():
        rows = [r for r in hard + second if r["control"] == slug]
        result.append(f"| {title} | {len(rows)//2} | {breakdown(rows)} |")

    result += [
        "", "## Training and limits", "",
        "The original and new positions use one fit. Training used 912 distinct Gilgamesh readings and "
        "371 readings from three other works. Etana II contributed 110, Righteous Sufferer I contributed "
        "119 and The Poor Man of Nippur contributed 142. Of the last 142, one inferred group supplied 140. "
        "All 32 new pairs are Neo-Assyrian. Their nine positive groups also occur in the original study. "
        "The positions and two control works are new, so this tests transfer with shared manuscript groups.",
        "", "The character classifier uses logistic regression on substrings of two to five characters. "
        "The context classifier uses local co-occurrence embeddings and ridge regression. A linear "
        "ranker learns how to combine their scores with overlap and BM25. To generate its training scores, "
        "each of three folds holds out one negative work and whole positive groups. Other copies at the "
        "same positive positions and identical sequences are removed from that fold. The fit uses no "
        "test scores, labels or catalogue features. Higher scores favor Gilgamesh. They are not probabilities.",
        "", "Standardized coefficients in the main fit were " +
        ", ".join(f"{lr.METHODS[k]} {v:+.3f}" for k, v in zip(lr.FEATURES, model.coef)) +
        ". These are conditional weights on correlated inputs. They do not measure independent evidence.",
        "", "Before scoring, the criterion was to beat both baselines on the 42 original and 32 new "
        "pairs without losing hits at 17 on the full original panel. The additional holdouts were "
        "designed afterward to probe single-group readings. Three outer folds rotate entire groups out "
        "of the original reference. Each fold trains all models again, using the same settings. "
        "These additional readings and their matches reuse works and some manuscript groups. "
        "Treat all results as exploratory, especially the smaller subsets.",
        "", "This test compares readings of known works. It does not measure performance on the full "
        "Fragmentarium, place lines at a lacuna, recover missing text or confirm an attribution.", "",
        "## Sources and replay", "",
        "The source is the [Electronic Babylonian Library corpus](https://www.ebl.lmu.de/corpus/). "
        "The [Gilgamesh](https://www.ebl.lmu.de/corpus/L/1/4) reference comes from the saved April "
        "edition. The original controls were the Poem of Creation, Erra and Išum, Anzû and Nergal and "
        "Ereškigal. The five additional chapter displays were accessed on 12 December 2026.", "",
        "- Training used [Etana II](https://www.ebl.lmu.de/corpus/L/1/9/SB/II), "
        "[Righteous Sufferer I](https://www.ebl.lmu.de/corpus/L/2/2/SB/I) and "
        "[The Poor Man of Nippur](https://www.ebl.lmu.de/corpus/L/1/11/SB/-).",
        "- New controls used [Descent of Ištar](https://www.ebl.lmu.de/corpus/L/1/8/SB/-) and "
        "[Cuthaean Legend](https://www.ebl.lmu.de/corpus/L/1/12/SB/-).",
        "", "Run `python3 -B scripts/ml_study.py` from the working repository with NumPy installed. "
        "Add `--csv scores.csv --html explorer.html` for per-reading predictions and the unblinded explorer. "
        "Data selection and frozen source hashes are documented in `data/ml/`.", "",
    ]
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Write per-reading scores and research labels")
    parser.add_argument("--html", type=Path, help="Write the unblinded offline comparison")
    args = parser.parse_args()
    if args.html and args.csv and args.html.resolve() == args.csv.resolve():
        parser.error("Choose distinct paths for CSV and HTML")
    model, original, hard, second = panels()
    stress = stress_test()
    rows = export_rows(original, second, stress)
    if args.csv:
        write_predictions(args.csv, rows)
    if args.html:
        args.html.write_text(render_html(rows), encoding="utf-8")
    print(report(model, original, hard, second, stress), end="")


if __name__ == "__main__":
    main()
