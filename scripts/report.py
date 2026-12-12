"""Render browsable Markdown from the saved eBL search, without a network or model cache."""

import argparse
import json
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import quote

if __package__:
    from .assemble import SB_TABLETS, compute_stats, process_tablet
    from .retrieval import priority_level, shortlist
else:
    from assemble import SB_TABLETS, compute_stats, process_tablet
    from retrieval import priority_level, shortlist

ROOT = Path(__file__).resolve().parents[1]
FRAGMENTS_DIR = ROOT / "data" / "fragments"
OUTPUT_DIR = ROOT / "output"

# Manual annotations from the original research notes, kept separate from the
# automated screen. These are flags for further review, never training labels.
ALTERNATIVE_READINGS = {
    "1891,0509.54": "Erra V",
    "K.19851": "Erš. 181–2",
    "Sm.2094": "Sargon?",
}


def clean(value):
    """Keep catalogue descriptions, including embedded newlines, in one table cell."""
    return escape(" ".join(str(value or "").split()), quote=False).replace("|", "&#124;") or "—"


def excerpt(value, limit):
    """Show when the acquisition step clipped a catalogue field."""
    text = clean(value)
    if value and len(value) == limit:
        return text.rpartition(" ")[0] + "…" if " " in text else text + "…"
    return text


def link(row):
    fid = row["fragment_id"]
    return f"[{clean(fid)}](https://www.ebl.lmu.de/library/{quote(fid, safe=',.-')})"


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    return "\n".join(lines)


def markdown(*parts):
    return "\n\n".join(part for part in parts if part) + "\n"


def render_fragment_candidates(hunt):
    """Full first pass, with the original corpus-link result for each fragment."""
    meta = hunt["metadata"]
    new, linked = hunt["new_discoveries"], hunt["already_known"]
    parts = [
        "# First-pass fragment matches",
        f"Screened {meta['fragments_searched']:,} fragments at an overlap threshold of "
        f"{meta['score_threshold']}. Each fragment appears once, with its best matching tablet.",
        "The initial filter checks structured corpus links only. A missing link does not "
        "rule out an existing identification in the notes. See the [ensemble review](ensemble.md) "
        "for the additional reference checks and [the saved data](../data/fragments/all_candidates.json) "
        "for the complete input.",
    ]
    for label, group in (("No Gilgamesh link recorded", new), ("Already linked", linked)):
        parts.append(f"## {label} ({len(group):,})")
        ordered = sorted(group, key=lambda r: (-r["score"], r["fragment_id"]))
        parts.append(table(
            ["Fragment", "Tablet", "Score", "Shared n-grams", "Corpus links"],
            ((link(r), r["tablet"], f"{r['score']:.4f}", r["overlap_size"],
              clean(r.get("corpus_links"))) for r in ordered),
        ))
    return markdown(*parts)


def render_hunt_summary(hunt):
    candidates = hunt["new_discoveries"]
    by_tablet = Counter(c["tablet"] for c in candidates)
    ordered = sorted(candidates, key=lambda c: (-c["overlap_size"], -c["score"], c["fragment_id"]))
    return markdown(
        "# Fragment search by overlap size",
        "The first pass records one tablet per fragment. The counts below exclude fragments "
        "already linked to Gilgamesh. Overlap size determines review order. It cannot establish an attribution.",
        table(["Tablet", "Matches"], ((t, by_tablet[t]) for t in SB_TABLETS)),
        table(["Shared n-grams", "Matches"], [
            ("5 or more", sum(c["overlap_size"] >= 5 for c in candidates)),
            ("3–4", sum(3 <= c["overlap_size"] < 5 for c in candidates)),
            ("Fewer than 3", sum(c["overlap_size"] < 3 for c in candidates)),
        ]),
        "## Highest overlaps",
        "The first 25 rows appear here. See [all matches](fragment_candidates.md) for the complete "
        "list and [the final report](final_report.md) for the subsequent filters.",
        table(["Fragment", "Tablet", "Shared n-grams", "Score"],
              ((link(r), r["tablet"], r["overlap_size"], f"{r['score']:.4f}") for r in ordered[:25])),
    )


def render_classification(results):
    """Display the single-method baseline, including alternate chapter matches."""
    parts = [
        "# Chapter ranking by standard n-gram overlap",
        f"The baseline scored {len(results):,} fragments. The ranking heuristic combines "
        "chapter rank (40%), relative score (30%) and the share of Gilgamesh chapters "
        "in the top ten (30%). The legacy field `probability` in the "
        "[saved results](../data/fragments/classification.json) is not a calibrated probability.",
        "These ranks precede the reference checks and other signals in the [ensemble](ensemble.md). "
        "The best Gilgamesh chapter can differ from the highest-ranked chapter overall.",
        table(["Fragment", "Best Gilgamesh rank", "Chapters", "Top match", "Score"],
              ((link(r), r["best_gilg_rank"], r["total_chapters"], clean(r["top_match_id"]),
                f"{r['probability']:.3f}") for r in results)),
        "## Closest chapters",
    ]
    for row in results:
        matches = table(["Rank", "Chapter", "Overlap score"],
                        ((r["rank"], clean(r["id"]), f"{r['score']:.4f}") for r in row["top_10"]))
        parts.append(f"<details><summary>{clean(row['fragment_id'])}</summary>\n\n{matches}\n\n</details>")
    return markdown(*parts)


def disposition(row):
    """Return one mutually exclusive disposition before applying editorial notes."""
    if row["ruled_out"]:
        return "Negative reference"
    if row["already_known"]:
        return "Prior reference"
    if priority_level(row["ensemble_score"], row["methods_agreeing"]) in ("HIGH", "VERY HIGH"):
        return "Shortlisted"
    return "Below threshold"


def ensemble_table(rows):
    return table(
        ["Fragment", "Tablet", "Score", "Signals", "Standard rank", "TF-IDF rank", "Vocabulary hits", "Metadata"],
        ((link(r), r["hunt_tablet"], f"{r['ensemble_score']:.3f}", f"{r['methods_agreeing']}/4",
          r["m1_standard"]["gilg_rank"], r["m2_tfidf"]["gilg_rank"],
          r["m3_vocab"]["hits"], f"{r['m4_metadata']['score']:.2f}") for r in rows),
    )


def render_ensemble(results):
    """Render all rows, including low scores and excluded controls, exactly once."""
    parts = [
        "# Ensemble results",
        f"Scored **{len(results):,} fragments**. A shortlist entry requires a score of at least "
        "0.500, at least three supporting signals and no prior or negative reference flag. "
        "Negative references take precedence. The other reference flag can include tentative "
        "mentions of Gilgamesh.",
        "The ranks give the position of the first Gilgamesh chapter in each comparison. "
        "The tablet column records the initial search match. The scores rank fragments for "
        "inspection and do not estimate a probability. See the [final report](final_report.md) "
        "for the separate review of competing attributions and "
        "[the saved records](../data/fragments/ensemble.json) for individual sign weights.",
    ]
    for status in ("Shortlisted", "Negative reference", "Prior reference", "Below threshold"):
        group = [r for r in results if disposition(r) == status]
        parts.append(f"## {status} ({len(group)})")
        if group:
            parts.append(ensemble_table(group))
        if group and status != "Below threshold":
            parts.append(table(
                ["Fragment", "Catalogue description", "Notes", "Metadata contributions"],
                ((clean(r["fragment_id"]), excerpt(r.get("description"), 80), excerpt(r.get("notes"), 100),
                  clean(", ".join(r["m4_metadata"]["reasons"]))) for r in group),
            ))
    return markdown(*parts)


def preservation():
    """Recount each tablet directly from the first variant of each eBL line."""
    columns = ("total", "complete", "partial", "fragmentary", "reconstructed", "missing")
    totals = Counter()
    rows = []
    for name in SB_TABLETS:
        stats = compute_stats(process_tablet(name))
        if not stats["total"]:
            raise ValueError(f"Missing or empty Standard Babylonian tablet {name}")
        counts = {key: stats[key] for key in columns}
        totals.update(counts)
        rows.append((name, *counts.values()))
    rows.append(("**Total**", *(f"**{totals[k]:,}**" for k in columns)))
    return totals, table(
        ["Tablet", "Lines", "Complete", "Partial", "Fragmentary", "Reconstructed", "Missing"], rows
    )


def render_final(hunt, baseline, results):
    totals, tablet_table = preservation()
    n = totals["total"]
    covered = n - totals["missing"]
    restored = covered - totals["complete"]
    meta = hunt["metadata"]
    pool, linked = hunt["new_discoveries"], hunt["already_known"]
    selected = shortlist(pool)
    missing = {r["fragment_id"] for r in selected} - {r["fragment_id"] for r in results}
    counts = Counter(disposition(r) for r in results)
    screened = [r for r in results if disposition(r) == "Shortlisted"]
    by_signal = Counter(r["methods_agreeing"] for r in screened)
    flagged = [r for r in screened if r["fragment_id"] in ALTERNATIVE_READINGS]
    review = [r for r in screened if r["fragment_id"] not in ALTERNATIVE_READINGS]
    other_refs = [r for r in results if r["already_known"] or r["ruled_out"]]
    chapters = {r["total_chapters"] for r in baseline}
    chapter_text = f" across {next(iter(chapters))} chapters" if len(chapters) == 1 else ""
    return markdown(
        "# Searching for the Standard Babylonian *Epic of Gilgamesh*",
        f"Mitchell Spencer · [Electronic Babylonian Literature](https://www.ebl.lmu.de/corpus/L/1/4) "
        f"· Search snapshot {meta['timestamp'][:10]}",
        f"The first pass searched **{meta['fragments_searched']:,} transliterated fragments**. "
        f"The four-signal model scored **{len(results)}** of the {len(selected)} selected for comparison. "
        f"After checking references, **{len(screened)}** pass the automated screen. "
        f"Of these, {len(flagged)} have competing attributions flagged during manual review, "
        f"leaving **{len(review)} for closer reading**. No new manuscript identification follows "
        "from a score alone.",
        "## From the search to the reading list",
        table(["Step", "Fragments", "Selection"], [
            ("First pass", f"{len(pool)+len(linked):,}", f"Length-weighted n-gram overlap ≥ {meta['score_threshold']}"),
            ("Corpus links", f"{len(pool):,}", f"Set aside {len(linked)} with a structured Gilgamesh link"),
            ("Selection", len(selected), "At least five shared n-grams, ordered by count, overlap score and ID, capped at 100"),
            ("Single-method ranking", len(baseline), f"Standard overlap{chapter_text}"),
            ("Ensemble", len(results), "Saved four-signal results"),
            ("Reference checks", len(results) - len(other_refs),
             f"Set aside {counts['Prior reference']} prior and {counts['Negative reference']} negative references"),
            ("Automated screen", len(screened), f"{by_signal[4]} with four supporting signals and {by_signal[3]} with three"),
            ("Reading list", len(review), f"Set aside {len(flagged)} competing readings for separate review"),
        ]),
        ("No ensemble score was saved for " + ", ".join(sorted(missing)) + ".") if missing else "",
        "The first pass checks catalogue links. The later screen also checks notes and references. "
        "Even a tentative mention can trigger the prior-reference flag. An explicit negative "
        "mention takes precedence. A scholar still needs to read the cited text in context.",
        "## How to read the scores",
        "Both overlap methods count as supporting signals if a Gilgamesh chapter ranks in the top five. "
        "The other two signals require at least three distinctive vocabulary hits and a metadata score "
        "of at least 0.20, respectively. A second-place ranking can therefore count as support.",
        "The model weights standard overlap at 25%, TF-IDF overlap at 30%, vocabulary at 25% and "
        "metadata at 20%. It boosts four-signal scores by 15% and reduces scores with at most one "
        "supporting signal by 30%. The overlap methods share inputs. The scores are ranking heuristics "
        "and cannot establish accuracy or the likelihood of a correct attribution.",
        "The automated screen requires **a score ≥ 0.500 and at least three supporting signals** "
        "after the reference checks. The tablet column shows the initial search match. "
        "The rank columns show the position of the first Gilgamesh chapter under each method.",
        f"## Reading list ({len(review)})",
        ensemble_table(review),
        "### Evidence to check against the tablets",
        "These observations come from the original close reading of the catalogue descriptions. "
        "Check each fragment against other texts, its physical layout and the surviving signs.",
        *[f"- **{r['fragment_id']}** — {REVIEW_NOTES[r['fragment_id']]}"
          for r in review if r["fragment_id"] in REVIEW_NOTES],
        f"### Competing attributions ({len(flagged)})",
        "The earlier report noted these competing readings. This editorial decision is separate "
        "from the automated reference flags. The full [ensemble table](ensemble.md) retains their scores.",
        table(["Fragment", "Score", "Signals", "Alternative reading", "Catalogue note"],
              ((link(r), f"{r['ensemble_score']:.3f}", f"{r['methods_agreeing']}/4",
                ALTERNATIVE_READINGS[r["fragment_id"]], excerpt(r.get("notes"), 100)) for r in flagged)),
        f"### Reference checks ({len(other_refs)})",
        table(["Fragment", "Score", "Signals", "Flag", "Catalogue note"],
              ((link(r), f"{r['ensemble_score']:.3f}", f"{r['methods_agreeing']}/4",
                disposition(r), excerpt(r.get("notes"), 100)) for r in other_refs)),
        "## Preservation across the twelve tablets",
        f"Of **{n:,} lines**, {covered:,} ({covered/n:.1%}) have alphabetic text in the first "
        f"reconstruction variant. Of these, **{totals['complete']:,}** ({totals['complete']/n:.1%} of all "
        f"lines) have no bracketed letters and **{restored:,}** contain at least one bracketed letter. "
        f"The remaining **{totals['missing']:,}** have no alphabetic text.",
        "The columns count lines by the share of alphabetic characters inside square brackets. "
        "Complete means 0%, partial means above 0% through 50%, fragmentary means above 50% but below "
        "100%, and reconstructed means 100%. This measures editorial markup. It cannot determine "
        "how much clay survives or whether a scholar can read each sign.",
        tablet_table,
        "The [composite text](epic_of_gilgamesh.txt) marks both types of mixed lines "
        f"in its summary ({totals['partial']+totals['fragmentary']:,} combined). Each line appears in one "
        "column of the table above.",
        "## Evidence and provenance",
        "- [First-pass matches](fragment_candidates.md) and [overlap counts](report.md)\n"
        "- [Single-method chapter ranking](classification.md) and [ensemble details](ensemble.md)\n"
        "- [Sign alignments](alignments.md), [transliteration alignments](alignments_v2.md) "
        "and [gap analysis](gap_analysis.md)\n"
        "- [Earlier alignment notes](discovery_report.md) and [saved inputs](../data/fragments/)",
        "The original study used the eBL Fragmentarium and the "
        "[eBL n-gram matcher](https://github.com/ElectronicBabylonianLiterature/ngram-matcher). "
        "Run `python scripts/report.py` at the repository root to rebuild the tables from the "
        "saved scores and chapter records. This step does not repeat the live search.",
        "### Further reading",
        "- George, A. R. (2003). *The Babylonian Gilgamesh Epic*. Oxford University Press.\n"
        "- Simonjetz, F. et al. (2024). *Reconstruction of Cuneiform Literary Texts as Text Matching*. LREC-COLING.\n"
        "- Worthington, M. (2012). *Principles of Akkadian Textual Criticism*. De Gruyter.",
    )


REVIEW_NOTES = {
    "BM.99247": "The catalogue suggests a letter or communication. Check the format and genre before attributing the shared signs to the epic.",
    "1902,0510.32": "Compare the passage with the Series of Ox and Horse, which ranked ahead of Gilgamesh in the original analysis.",
    "K.14632": "The description calls this a letter. Check whether formulaic language explains its overlap with Tablet XI.",
    "K.13011": "Check whether the formula “atta tallika” is specific enough to distinguish the epic from other texts.",
    "K.15525": "The description tentatively suggests a mythological text. Compare the double column ruling against the proposed context.",
    "K.17302": "The catalogue mentions omens. Compare the script and surviving signs against omen texts.",
}


def render_alignments(rows):
    """Keep alternative positions visible without treating the heuristic as a probability."""
    parts = [
        "# Positional sign alignments",
        f"{len(rows)} sliding-window comparisons against composite sign sequences. "
        "The best position maximises consecutive matching lines, then overlap. "
        "A position indexes the composite sequence and may differ from the "
        "[transliteration alignment](alignments_v2.md). A high score cannot establish authorship "
        "or override [reference exclusions](ensemble.md).",
    ]
    for r in rows:
        parts.append(f"### {link(r)} · Tablet {r['tablet']}, {r['best_position']}")
        parts.append(f"{r['sign_matches']}/{r['total_signs']} signs matched over "
                     f"{r['consecutive_lines']} consecutive lines out of {r['num_frag_lines']}. "
                     f"Initial overlap of {r['hunt_overlap']} n-grams. "
                     f"Alignment heuristic {r['confidence_pct']:.3f} ({r['confidence_level']}).")
        if r.get("description"):
            parts.append(excerpt(r["description"], 80))
        parts.append(table(["Lines", "Score", "Matched signs", "Consecutive lines"],
                           ((p["lines"], f"{p['score']:.3f}", p["matches"], p["consecutive"])
                            for p in r["top_3_positions"])))
    return markdown(*parts)


def render_visual_alignments(rows):
    parts = [
        "# Transliteration alignments",
        f"Compared {len(rows)} fragments against chapter readings, line by line. "
        "The labels describe token overlap and consecutive matching lines. "
        "See [the ensemble results](ensemble.md) for the reference checks.",
    ]
    for row in rows:
        tag = " · prior reference" if row.get("already_known_gilgamesh") else ""
        parts.append(f"### {link(row)} · {row['level']}{tag}")
        if row.get("description"):
            parts.append(excerpt(row["description"], 80))
        if row.get("notes"):
            parts.append(excerpt(row["notes"], 100))
        parts.append(f"```text\n{row['visual'].rstrip()}\n```")
    return markdown(*parts)


def validate_run(hunt, baseline, results):
    """Catch mixed runs before replacing any combined reports.

    Historical fetches can be incomplete. Permit missing scores and report
    the omissions, but fail on duplicate rows or results from a different pool.
    """
    def index(rows):
        records = {r["fragment_id"]: r for r in rows}
        if len(records) != len(rows):
            raise ValueError("Duplicate fragment ID in saved results")
        return records

    index(hunt["new_discoveries"] + hunt["already_known"])
    pool = index(shortlist(hunt["new_discoveries"]))
    for rows in (baseline, results):
        for fid, row in index(rows).items():
            if fid not in pool or row["hunt_tablet"] != pool[fid]["tablet"]:
                raise ValueError(f"Saved scores disagree with the first-pass selection for {fid}")
    for row in results:
        if row["already_known"] and row["ruled_out"]:
            raise ValueError(f"Conflicting reference flags for {row['fragment_id']}")


def build_reports():
    def load(name):
        return json.loads((FRAGMENTS_DIR / name).read_text(encoding="utf-8"))

    hunt = load("all_candidates.json")
    baseline = load("classification.json")
    results = load("ensemble.json")
    validate_run(hunt, baseline, results)
    return {
        "report.md": render_hunt_summary(hunt),
        "fragment_candidates.md": render_fragment_candidates(hunt),
        "classification.md": render_classification(baseline),
        "ensemble.md": render_ensemble(results),
        "final_report.md": render_final(hunt, baseline, results),
        "alignments.md": render_alignments(load("alignments.json")),
        "alignments_v2.md": render_visual_alignments(load("alignments_v2.json")),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Return a nonzero exit code on report drift.")
    args = parser.parse_args()
    try:
        reports = build_reports()
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Cannot build reports: {exc}\n")
    if args.check:
        stale = [name for name, body in reports.items()
                 if not (OUTPUT_DIR / name).is_file() or (OUTPUT_DIR / name).read_text(encoding="utf-8") != body]
        if stale:
            parser.exit(1, f"Regenerate with python scripts/report.py. Out of date: {', '.join(stale)}\n")
        print(f"Verified {len(reports)} Markdown reports.")
        return
    OUTPUT_DIR.mkdir(exist_ok=True)
    for name, body in reports.items():
        (OUTPUT_DIR / name).write_text(body, encoding="utf-8")
        print(f"Wrote output/{name}")


if __name__ == "__main__":
    main()
