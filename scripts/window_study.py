"""Compare contrastive learning and same-manuscript context on matched readings."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

if __package__:
    from . import contrastive, control_panel, controls, learned_ranker as lr, line_placement
    from . import ml_data, ml_stress, ml_study, passage_windows, window_audit
else:
    import contrastive
    import control_panel
    import controls
    import learned_ranker as lr
    import line_placement
    import ml_data
    import ml_stress
    import ml_study
    import passage_windows
    import window_audit


NAMES = {"original": "Original", "transfer": "Transfer", "stress": "Group holdouts",
         "audit": "Disjoint audit"}
METHODS = {"bm25": "BM25", "pooled": "Pooled ridge", "ranker": "Previous ranker",
           "initial": "Untrained projection", "contrast": "Contrastive"}
BUDGET = controls.BUDGET


def combine(center, extras):
    """Assign half the weight to the anchor. Missing context leaves the score unchanged."""
    return (center + mean(extras)) / 2 if extras else center


class Fold:
    def __init__(self, refs, negatives, sizes):
        self.reference = line_placement.Placement(refs, sizes)
        self.training_groups = {r.group for r in refs + negatives}
        self.base = lr.LearnedRanker(refs, negatives)
        positive = list(lr.representatives(refs))
        self.pool = lr.ContextModel([r.tokens for r in positive], [r.tokens for r in negatives],
                                    representation="pooled")
        train = positive + negatives
        self.encoder = contrastive.Projector(
            self.pool.transform([r.tokens for r in train]),
            [True] * len(positive) + [False] * len(negatives),
            [r.group for r in train],
        )

    def line_scores(self, sequences):
        features = self.pool.transform(sequences)
        initial, contrast = self.encoder.predict(features)
        scores = self.base.predict(sequences)
        for pred, a, b, c in zip(scores, initial, contrast, self.pool.predict(sequences), strict=True):
            pred.update(initial=float(a), contrast=float(b), pooled=float(c))
        return {tokens: {m: round(pred[m], 12) for m in METHODS}
                for tokens, pred in zip(sequences, scores, strict=True)}

    def score(self, items, windows):
        """Only opaque query keys and the actual passages are available for attribution."""
        inputs = {}
        sequences = {}
        for item in items:
            key = item["id"]
            tokens = tuple(item["tokens"])
            sides = windows[key]
            inputs[key] = tokens, sides
            for seq in (tokens, *sides.values()):
                sequences[seq] = None
        predictions = self.line_scores(list(sequences))
        output = {}
        for key, (center, sides) in inputs.items():
            result = predictions[center].copy()
            for method in METHODS:
                extra = [predictions[seq][method] for seq in sides.values()]
                result[method + "_multi"] = round(combine(result[method], extra), 12)
            output[key] = result
        return output


def assess(model, name, fold, numbered, windows):
    samples = [pair for _, pair in numbered]
    if any(row["group"] in model.training_groups for pair in samples for row in pair):
        raise ValueError("A query manuscript was included in fitting")
    predictions = model.score(controls.packet(samples)["items"], windows)
    rows = []
    for number, pair in numbered:
        members = []
        for i, row in enumerate(pair):
            key = controls.blind_id(row)
            target = (row["chapter"], row["position"]) if i == 0 else None
            probe = model.reference.probe(tuple(row["tokens"]), windows[key], target)
            members.append(dict(row, panel=name, fold=fold, id=key, pair=number, positive=i == 0,
                                sides=windows[key], **predictions[key], **probe))
        p, n = members
        def lengths(row):
            return {d: sum(map(bool, vals)) for d, vals in row["sides"].items()}
        if lengths(p) != lengths(n):
            raise ValueError("Mismatched context budgets")
        if name != "original" and p["indexed"]:
            raise ValueError("Unexpected coverage for a held-out position")
        for member in members:
            member["uncovered"] = not p["indexed"]
        rows.extend(members)
    return rows


def source_keys(row):
    """Use witness and display position to detect context shared across query windows."""
    for delta in [0, *row["sides"]]:
        yield row["chapter"], row["witness"], row["position"] + delta


def run():
    original, refs = controls.load_panel()
    negatives, transfer, _ = ml_data.load()
    windows = passage_windows.load()
    sizes = {t: len(c["lines"]) for t, c in control_panel.positives()}
    model = Fold(refs, negatives, sizes)
    rows = assess(model, "original", 0, list(enumerate(original, 1)), windows)
    rows += assess(model, "transfer", 0, list(enumerate(transfer, 1)), windows)
    audit, audit_sides = window_audit.load()
    extra = assess(model, "audit", 0, list(enumerate(audit, 1)), audit_sides)
    if any(row["supported"] or len(row["sides"]) != 2 for row in extra):
        raise ValueError("The disjoint audit requires full windows with no reference support")
    rows += extra
    for fold, train, held in ml_study.stress_folds(ml_stress.load(), refs):
        rows += assess(Fold(train, negatives, sizes), "stress", fold, held, windows)
    source_counts = Counter(k for row in rows for k in source_keys(row))
    for row in rows:
        row["shared"] = any(source_counts[k] > 1 for k in source_keys(row))
    if any(row["shared"] for row in extra):
        raise ValueError("Audit windows overlap another test passage")
    return sorted(rows, key=lambda r: (r["panel"], r["pair"], not r["positive"]))


def paired_subset(rows, condition):
    """Select or omit an entire matched pair. Pair numbers are local to a panel."""
    found = defaultdict(dict)
    for row in rows:
        members = found[row["panel"], row["pair"]]
        if row["positive"] in members:
            raise ValueError("Repeated member of pair")
        members[row["positive"]] = row
    return [row for pair in found.values() if condition(pair[True], pair[False])
            for row in (pair[True], pair[False])]


def cohorts(rows):
    for name in NAMES:
        yield name, paired_subset(rows, lambda p, n: p["panel"] == name and p["uncovered"])


def usable(rows):
    return paired_subset(rows, lambda p, n: p["sides"])


def rate(rows, method):
    if len({r["panel"] for r in rows}) != 1:
        raise ValueError("Evaluate one non-empty panel at a time")
    return ml_study.rate(rows, method)


def hits(rows, method):
    return ml_study.at_k(rows, method, BUDGET)


def render_html(rows):
    template = Path(__file__).with_name("window_explorer.html").read_text(encoding="utf-8")
    data = json.dumps({"rows": rows}, ensure_ascii=False, separators=(",", ":"))
    return template.replace("<!--WINDOW_DATA-->", data.replace("<", "\\u003c"))


def write_csv(path, rows):
    fields = ["panel", "fold", "pair", "id", "positive", "chapter", "position", "witness", "group",
              "uncovered", "supported", "shared", "before", "after",
              *METHODS, *(m + "_multi" for m in METHODS),
              "ordered_score", "reversed_score", "center_rank", "flanks_rank", "ordered_rank", "reversed_rank"]
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        out.writeheader()
        for row in rows:
            out.writerow(dict(row, before=sum(map(bool, row["sides"].get(-1, ()))),
                              after=sum(map(bool, row["sides"].get(1, ())))))


def change(rows, method):
    first = rate(rows, method)
    multi = rate(rows, method + "_multi")
    return f"{first:.1%} → {multi:.1%}"


def stability(rows, method):
    before, after = method, method + "_multi"
    low, high = ml_study.paired_resampling(rows, before, method=after)
    delta = rate(rows, after) - rate(rows, before)
    return f"{100 * delta:+.1f} | {100 * low:+.1f} to {100 * high:+.1f}"


def placements(rows):
    positives = [r for r in rows if r["positive"]]
    counts = []
    for key in ("center_rank", "flanks_rank", "ordered_rank", "reversed_rank"):
        counts.append(sum(r[key] is not None and r[key] <= 10 for r in positives))
    return " | ".join(map(str, [len(positives), sum(r["supported"] for r in positives), *counts]))


def report(rows):
    original = [r for r in rows if r["panel"] == "original"]
    covered = usable([r for r in original if not r["uncovered"]])
    groups = dict(cohorts(rows))
    matched = {k: usable(v) for k, v in groups.items()}
    first = matched["original"]
    audit = matched["audit"]
    lines = [
        "# Does the neighboring text help identify Gilgamesh?", "",
        f"On {len(first)//2} original pairs with usable context and no indexed center, the previous "
        f"ranker went from {controls.paired(first, 'ranker')[0]} to {controls.paired(first, 'ranker_multi')[0]} "
        f"wins. The contrastive model went from {controls.paired(first, 'contrast')[0]} to "
        f"{controls.paired(first, 'contrast_multi')[0]}. The strongest method varied across panels.", "",
        f"**Harder check.** On {len(audit)//2} previously unused, nonoverlapping pairs, no Gilgamesh "
        "line in the three-line window had a reading at its assigned reference position. The previous "
        f"ranker scored {change(audit, 'ranker')} and the contrastive model scored {change(audit, 'contrast')}. "
        "This additional audit was designed after seeing the earlier comparisons. The models stayed fixed.",
        "", "## Work attribution", "",
        "A win means a Gilgamesh reading scores above its matched reading from another work. Ties "
        "count half. Chance is 50%. Each cell compares **center alone → center with matched neighbors** "
        "on exactly the same pairs. All centers in these panels lack a reading at the assigned position "
        "in the test fold’s reference. Original and transfer groups can still have multiple readings "
        "elsewhere in the saved edition.", "",
        "| Panel | Usable / total | BM25 | Pooled ridge | Previous ranker | Contrastive |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for key, rs in matched.items():
        values = " | ".join(change(rs, m) for m in ("bm25", "pooled", "ranker", "contrast"))
        lines.append(f"| {NAMES[key]} | {len(rs)//2}/{len(groups[key])//2} | {values} |")

    lines += [
        "", "The original panel uses the previous study’s uncovered positions. Transfer uses new "
        "positions and two other works. Its nine positive manuscript groups recur from the original study. The group "
        "holdouts rotate whole groups out of the reference in three folds. The disjoint audit reuses "
        "works but has no overlapping display positions within the audit or with previous test windows. "
        "It covers 13 positive and nine control groups. Only one pair uses two previously unseen groups.",
        "", "## Include cases without usable neighbors", "",
        "Counts below use the full panels with an absent center. If either pair member lacks usable "
        "matching context, both keep their single-line score. Gains and losses refer to the previous "
        "ranker when neighbors are added.", "",
        "| Panel | Pairs | Previous ranker wins | Gained | Lost | Contrastive wins |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for key, rs in groups.items():
        gained = paired_subset(rs, lambda p, n: p["ranker"] <= n["ranker"]
                               and p["ranker_multi"] > n["ranker_multi"])
        lost = paired_subset(rs, lambda p, n: p["ranker"] > n["ranker"]
                             and p["ranker_multi"] <= n["ranker_multi"])
        wins = {k: controls.paired(rs, k)[0] for k in
                ("ranker", "ranker_multi", "contrast", "contrast_multi")}
        lines.append(f"| {NAMES[key]} | {len(rs)//2} | {wins['ranker']} → {wins['ranker_multi']} | "
                     f"{len(gained)//2} | {len(lost)//2} | {wins['contrast']} → {wins['contrast_multi']} |")
    lines += [
        "", "## Isolate contrastive learning", "",
        "Here all eligible and ineligible centers count. Where context is missing, the last two columns "
        "retain the center score. The untrained control starts with the same three random projections "
        "and the same labeled centroid scoring rule. Only the projection training is disabled.", "",
        "| Panel | Pairs | Untrained center | Trained center | Untrained with context | Trained with context |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for key, rs in groups.items():
        values = " | ".join(f"{rate(rs, m):.1%}" for m in ("initial", "contrast", "initial_multi", "contrast_multi"))
        lines.append(f"| {NAMES[key]} | {len(rs)//2} | {values} |")

    lines += [
        "", "## Dependence and sensitivity", "",
        "Differences are percentage points gained by adding context. The ranges are the middle 95% "
        "of 5,000 draws resampling positive and control manuscript groups independently, with each "
        "pair weighted by the product of its group counts. Empty draws are discarded. These are "
        "sensitivity checks conditional on the fitted models and the selected works.", "",
        "| Panel | Previous ranker | Resampled range | Contrastive | Resampled range |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, rs in matched.items():
        lines.append(f"| {NAMES[key]} | {stability(rs, 'ranker')} | {stability(rs, 'contrast')} |")
    lines += [
        "", "The following subsets overlap. The no-support subset has no indexed reading at any "
        "supplied Gilgamesh position. The no-reuse subset omits a pair if either member shares a "
        "source row with any other window from that witness, including windows in another panel. "
        "Breaks count interruptions in retained readings, not estimated amounts of lost clay.", "",
        "| Panel | Restriction | Pairs | Previous ranker | Contrastive |",
        "|---|---|---:|---:|---:|",
    ]
    for key, rs in matched.items():
        if key == "audit":
            continue
        for desc, test in [
            ("Both neighbors", lambda p, n: len(p["sides"]) == 2),
            ("No support", lambda p, n: not p["supported"]),
            ("No reuse", lambda p, n: not p["shared"] and not n["shared"]),
            ("Equal added breaks", lambda p, n: sum(s.count("") for s in p["sides"].values())
             == sum(s.count("") for s in n["sides"].values())),
        ]:
            sub = paired_subset(rs, test)
            if sub:
                lines.append(f"| {NAMES[key]} | {desc} | {len(sub)//2} | {change(sub, 'ranker')} | "
                             f"{change(sub, 'contrast')} |")

    lines += [
        "", "## Fixed review budget", "",
        "This comparison ranks all 128 original readings together, including the covered positions. "
        "Half the readings are positives. Each row ranked costs one review. Context was equalized "
        "using known pairs, so the result is a diagnostic on a constructed sample. It cannot predict "
        "precision in the Fragmentarium or validate the 17 leads from April.", "",
        "| Method | Positives in first 17, center | With context | With context, center absent |",
        "|---|---:|---:|---:|",
    ]
    for m in ("bm25", "pooled", "ranker", "contrast"):
        top = controls.rank(original, m + "_multi")[:BUDGET]
        absent = sum(r["positive"] and r["uncovered"] for r in top)
        lines.append(f"| {METHODS[m]} | {hits(original, m)} | {controls.hits(top)} | {absent} |")
    lines += [
        "", "## Locating the line is a separate task", "",
        "These are counts of Gilgamesh centers placed in the top ten display rows by ordered BM25 "
        "alignment. A supported center has a reading at one or more supplied neighboring positions "
        "in the reference, regardless of vocabulary. ‘Reversed’ swaps the offsets of the neighbors "
        "without changing any text. Ties count at their last rank. The attribution methods above "
        "average text evidence without using line order.", "",
        "| Panel | Centers | Neighbor support | Center only | Neighbors only | In order | Reversed |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for key, rs in matched.items():
        lines.append(f"| {NAMES[key]} | {placements(rs)} |")
    lines.append(f"| Original, center indexed | {placements(covered)} |")
    lines += [
        "", "If the index lacks all supplied positions, this alignment cannot give the assigned row a "
        "positive vote. Work attribution can still succeed without locating the line. The edition’s "
        "display order can differ from the printed line numbers. No placement establishes a physical join.",
        "", "### Inspectable examples", "",
    ]
    for key, rs in matched.items():
        for r in rs:
            if r["positive"] and r["ordered_rank"] is not None and r["ordered_rank"] <= 10:
                lines.append(f"- {NAMES[key]}, pair {r['pair']} · {r['witness']} · Tablet {r['chapter']} "
                             f"display row {r['position']} · ordered rank {r['ordered_rank']}.")
    lines += [
        "", "## Method and provenance", "",
        "Only retained readings from a single manuscript enter a window. Adjacent display rows "
        "must share the same witness and section labels and have consecutive manuscript line numbers "
        "with matching prime and prefix. For each direction both sides of the pair contribute the same "
        "number of readable tokens, three to eight in the earlier panels and four on each side in "
        "the disjoint audit. The center receives half the weight. "
        "Available neighbors share the rest. A break blocks terms from crossing lost text. These rules "
        "give a continuity proxy, not proof that lines are physically adjacent.",
        "", "The previous ranker combines character, local context, overlap and BM25 scores. "
        "Pooled ridge fits a linear classifier to the average sign representation after normalization. "
        "The contrastive model projects the same pooled sign vectors to 32 dimensions. It brings "
        "readings from different manuscript groups in the same class closer together relative to "
        "the other class. It averages three fixed-seed cosine margins to normalized class centroids. "
        "The main fit uses 912 Gilgamesh readings and 371 controls. Each group holdout refits all "
        "models after removing its query groups. Labels and target positions are absent at inference.",
        "", "The [eBL corpus](https://www.ebl.lmu.de/corpus/) supplies editorial classifications. "
        "The original, transfer and group-holdout panels were examined in earlier work. No new expert "
        "adjudications were used. This is an exploratory evaluation of known works, not evidence of new "
        "fragments. Leave the historical search unchanged pending independent validation.", "",
        "Reproduce offline with `python3 -B scripts/window_study.py --csv scores.csv --html windows.html` "
        "and NumPy. The protocol and source fingerprints are in `data/ml/`. Both exports are unblinded.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Per-reading predictions, including research labels")
    parser.add_argument("--html", type=Path, help="Standalone, unblinded paired explorer")
    args = parser.parse_args()
    if args.html and args.csv and args.html.resolve() == args.csv.resolve():
        parser.error("Choose distinct files for the two exports")
    rows = run()
    if args.csv:
        write_csv(args.csv, rows)
    if args.html:
        args.html.write_text(render_html(rows), encoding="utf-8")
    print(report(rows), end="")


if __name__ == "__main__":
    main()
