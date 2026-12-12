"""Inspect saved fragment decisions offline. No network, matcher or third-party packages."""

import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
from string import Template
from urllib.parse import quote

if __package__:
    from . import report
    from .retrieval import shortlist, supporting_signals
else:
    import report
    from retrieval import shortlist, supporting_signals


def status(row):
    """Keep the editorial shortlist separate from the automatic screen."""
    if row is None:
        return "Unscored"
    result = report.disposition(row)
    if result != "Shortlisted":
        return result
    if row["fragment_id"] in report.ALTERNATIVE_READINGS:
        return "Competing reading"
    return "Reading list"


def evidence(row):
    """Expose the published values behind each of the four votes."""
    return (
        row["m1_standard"]["gilg_rank"], row["m2_tfidf"]["gilg_rank"],
        row["m3_vocab"]["hits"], row["m4_metadata"]["score"],
    )


def load_snapshot(directory=report.FRAGMENTS_DIR):
    hunt = json.loads((directory / "all_candidates.json").read_text(encoding="utf-8"))
    rows = json.loads((directory / "ensemble.json").read_text(encoding="utf-8"))
    selected = {r["fragment_id"]: r for r in shortlist(hunt["new_discoveries"])}
    report.validate_run(hunt, [], rows)
    scored = {}
    for row in rows:
        fid = row["fragment_id"]
        if supporting_signals(*evidence(row)) != row["methods_agreeing"]:
            raise ValueError(f"{fid} has an inconsistent signal count")
        scored[fid] = row
    ordered = sorted(selected, key=lambda fid: (-scored.get(fid, {}).get("ensemble_score", -1), fid))
    pairs = [(selected[fid], scored.get(fid)) for fid in ordered]
    counts = Counter(status(r) for r in scored.values())
    summary = {
        "Searched": hunt["metadata"]["fragments_searched"],
        "First pass": len(hunt["new_discoveries"]) + len(hunt["already_known"]),
        "Selected": len(selected),
        "Scored": len(scored),
        "Passed screen": counts["Reading list"] + counts["Competing reading"],
        "Reading list": counts["Reading list"],
    }
    return hunt["metadata"]["timestamp"][:10], summary, pairs


def reason(row):
    state = status(row)
    if state == "Unscored":
        return "Selected by the first pass. No ensemble score was saved. The reason is unknown."
    fid = row["fragment_id"]
    if state == "Competing reading":
        return "Set aside for comparison with " + report.ALTERNATIVE_READINGS[fid] + "."
    if state == "Reading list":
        return report.REVIEW_NOTES.get(fid, "Passed the screen. Check the signs and context against the tablet.")
    if state == "Below threshold":
        return "The score is below 0.500 or fewer than three signals support a match."
    if state == "Negative reference":
        return "A negative catalogue reference takes precedence over a matching name."
    return "A prior reference, possibly tentative, prompted exclusion from the reading list."


def explain(candidate, row):
    lines = [f"{candidate['fragment_id']}  /  {status(row)}",
             f"Tablet {candidate['tablet']}  ·  {candidate['overlap_size']} shared n-grams"]
    if row:
        std, tfidf, hits, meta = evidence(row)
        lines.extend([f"Score {row['ensemble_score']:.3f}  ·  {row['methods_agreeing']}/4 supporting signals",
                      f"Standard rank {std}  ·  TF-IDF rank {tfidf}  ·  Vocabulary hits {hits}  ·  Metadata {meta:.2f}"])
    lines.append(reason(row))
    if row and row.get("notes"):
        lines.append("Catalogue note: " + row["notes"].strip())
    return "\n".join(lines)


def fragment_card(candidate, row):
    fid = candidate["fragment_id"]
    tag = status(row)
    measures, details = "", [reason(row)]
    score = "No score"
    if row:
        std, tfidf, hits, meta = evidence(row)
        score = f"{row['ensemble_score']:.3f} · {row['methods_agreeing']}/4"
        metrics = [("Standard rank", std), ("TF-IDF rank", tfidf),
                   ("Vocabulary hits", hits), ("Metadata", f"{meta:.2f}")]
        measures = "<dl>" + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in metrics) + "</dl>"
        if row.get("description"):
            details.append("Description · " + row["description"].rstrip() + ("…" if len(row["description"]) == 80 else ""))
        if row.get("notes"):
            details.append("Catalogue note · " + row["notes"].rstrip() + ("…" if len(row["notes"]) == 100 else ""))
        if row["m4_metadata"].get("reasons"):
            details.append("Metadata · " + ", ".join(row["m4_metadata"]["reasons"]))
        signs = row["m3_vocab"].get("top_signs", [])
        if signs:
            details.append("Distinctive signs · " + ", ".join(s for s, _ in signs))
    notes = "".join(f"<p>{escape(note)}</p>" for note in details)
    return f"""<details data-status="{escape(tag)}">
<summary><strong>{escape(fid)}</strong><span>Tablet {escape(candidate['tablet'])}</span>
<span>{score}</span><span>{escape(tag)}</span></summary>
<div class="body">{measures}{notes}<p>{int(candidate['overlap_size'])} shared n-grams in the initial match.
<a target="_blank" rel="noreferrer" href="https://www.ebl.lmu.de/library/{quote(fid, safe=',.-')}">View eBL record</a></p></div>
</details>"""


def render_html(date, summary, pairs):
    template = Template(Path(__file__).with_name("explorer.html").read_text(encoding="utf-8"))
    counts = Counter(status(row) for _, row in pairs)
    return template.substitute(
        date=escape(date),
        numbers="".join(f"<div><dt>{escape(k)}</dt><dd>{v:,}</dd></div>" for k, v in summary.items()),
        options="".join(f'<option value="{escape(k)}">{escape(k)} ({v})</option>' for k, v in sorted(counts.items())),
        cards="\n".join(fragment_card(candidate, row) for candidate, row in pairs),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--fragment", metavar="ID", help="Inspect a selected record, e.g. K.18518")
    mode.add_argument("--html", type=Path, metavar="FILE", help="Write a self-contained HTML explorer")
    args = parser.parse_args()
    try:
        date, summary, pairs = load_snapshot()
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Cannot read snapshot: {exc}\n")
    if args.html:
        if args.html.suffix.lower() != ".html":
            parser.error("--html requires an .html output path")
        args.html.parent.mkdir(parents=True, exist_ok=True)
        args.html.write_text(render_html(date, summary, pairs), encoding="utf-8")
        print(f"Wrote {args.html} with {len(pairs)} records.")
        return
    if args.fragment:
        for candidate, row in pairs:
            if candidate["fragment_id"].casefold() == args.fragment.strip().casefold():
                print(explain(candidate, row))
                return
        parser.error(f"{args.fragment!r} is outside the selected set of {len(pairs)} records")
    print(f"Gilgamesh fragment search · {date}")
    for label, n in summary.items():
        print(f"{label:<20}{n:>7,}")
    print("\nHighest-ranked records for review")
    reading = [(c, r) for c, r in pairs if status(r) == "Reading list"]
    for candidate, row in reading[:5]:
        print(f"{candidate['fragment_id']:<16} {row['ensemble_score']:.3f}    {row['methods_agreeing']}/4 signals")
    print("\nScores prioritise review. They are not identification probabilities.")


if __name__ == "__main__":
    main()
