"""Replay the independent outer-line follow-up to the 38 preliminary dossiers."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import (control_panel, corpus_scan, gap_dossier, gap_leads, gap_search, neighbor_recall,
                   outer_context, survey, witnesses)
else:
    import control_panel
    import corpus_scan
    import gap_dossier
    import gap_leads
    import gap_search
    import neighbor_recall
    import outer_context
    import survey
    import witnesses

FILE = survey.BASE / "neighbors.json"
SHA = "da6f28fa13e9a5053af4f15d6ba1a1fea1073616ba11074beabca2a12a167c05"


def shortlist(data):
    """Keep the best location and check non-G rivals. Include XI 286 as a separate sensitivity."""
    for tag, source in data.items():
        for hit in source["matches"]:
            if hit["width"] > 2 or hit["location_rank"] != 1:
                continue
            if hit["gap"] == "XI/287" or hit["score"] > hit.get("competitor", {}).get("score", 0):
                yield tag, hit


def confirm(record, search, positions):
    """Search again at the proposed gap using only consecutive retained witness readings."""
    best = None
    width = search.gap.width
    for run in record["runs"]:
        for i in range(len(run) - width - 1):
            lines = run[i:i+width+2]
            if not gap_dossier.standard(lines):
                continue
            h, match = gap_dossier._candidate(record["id"], lines, search)
            if not match.anchored:
                continue
            extra = outer_context.support(run, i, search.gap, positions)
            h["outer"] = extra
            h["extra"] = sum(len(x["pairs"]) for x in extra)
            h["ml"] = None
            h["location_rank"] = search.placement(tuple(lines[0]["tokens"]), tuple(lines[-1]["tokens"]))
            if best is None or (bool(extra), h["score"]) > (bool(best["outer"]), best["score"]):
                best = h
    return best


def describe(fid, evidence):
    if not evidence:
        return ("Boundary check failed",
                "The current numbered readings do not reproduce both edges in a qualifying continuous passage.",
                "No qualifying central window for the third-line test.")
    if not evidence["outer"]:
        return ("No distinct third line",
                "The two boundaries match, but the next row adds no distinct adjacent pair after removing restorations and respecting breaks.",
                "No additional pair under the immediate-neighbor rule.")
    assessment = {
        "IM.77096": "An archival letter, edited in the Nippur governor’s archive, no. 92. The shared expressions are um-ma, ki-i and a-na. These short pairs do not establish a Gilgamesh passage.",
        "BM.47442": "The catalogue describes a copy of a land-sale contract from Babylon. The shared expressions are ki-ma, ki-i and a-na. Their occurrence does not displace that evidence.",
    }
    if fid not in assessment:
        raise ValueError(f"New corroborated window for {fid} requires review")
    detail = " · ".join(f"{r['label']} vs display row {r['position']} · " +
                        ", ".join("-".join(p) for p in r["pairs"]) for r in evidence["outer"])
    return "Competing attribution", assessment[fid], detail


def build(folder, trials=None):
    if __package__:
        from . import neighbor_nulls
    else:
        import neighbor_nulls
    data = survey.read(folder / "additional.json")
    chapters = dict(control_panel.positives())
    refs = witnesses.extract_readings(chapters.items())
    positions = defaultdict(list)
    frequencies = Counter()
    for r in refs:
        positions[r.tablet, r.line].append(r)
        frequencies.update(corpus_scan.anchors(r.tokens))
    index = gap_search.Reference(refs, {t: len(d["lines"]) for t, d in chapters.items()})
    gaps = {corpus_scan.gap_id(g): g for g in gap_dossier.gaps(chapters)}
    previous = survey.load()
    old = {c["id"] for c in previous["cases"]}
    snapshot = {r["_id"]: r["signs"] for r in survey.read(folder / "fragment_signs.json")}
    cases, receipts = [], {}
    for tag, h in shortlist(data):
        fid = h["id"]
        path = folder / "dossiers" / (fid + ".json")
        raw = survey.read(path)
        if snapshot.get(fid) != raw["signs"]:
            raise ValueError("Current sign sequence and full record differ for " + fid)
        receipts[fid] = corpus_scan.hash_file(path)
        item = gap_leads._record(fid, raw)
        gap = gaps[h["gap"]]
        evidence = confirm(item, index.masked(gap), positions)
        verdict, note, neighbors = describe(fid, evidence)
        other = h.get("competitor")
        rival = (f"Best rival in normalized signs · {other['work']}, {other['witness']} "
                 f"({other['score']:.3f}). This is a screening comparison only." if other and other["work"] else "")
        item.pop("runs")
        item.update(tablet=gap.tablet, label=corpus_scan.line_label(chapters, gap), position=gap.start,
                    width=gap.width, routes=["Outer-line check", tag], verdict=verdict, note=note,
                    neighbors=neighbors, rival=rival, links=h["other_editions"], citations=survey.bibliography(raw),
                    evidence=evidence, sign_score=h["score"] if tag == "signs" else None,
                    archive_score=h["score"] if tag == "archive" else None)
        cases.append(item)
    cases.sort(key=lambda r: (r["verdict"] != "Competing attribution", r["id"]))
    summary = {"counts": {k: v["counts"] for k,v in data.items()},
               "selected": len(cases), "overlap": sorted(old & set(receipts)),
               "a_na": frequencies["a","na"], "readings": len(refs),
               "recall": neighbor_recall.run(trials), "nulls": neighbor_nulls.run(folder, trials)}
    return {"summary": summary, "cases": cases, "hashes": receipts}


def load():
    if corpus_scan.hash_file(FILE) != SHA:
        raise ValueError("The follow-up snapshot has changed")
    return survey.read(FILE)


def combined(data):
    initial = survey.load()
    cases = initial["cases"] + data["cases"]
    return {"summary": dict(initial["summary"], selected=len(cases),
                            distinct=len({c["id"] for c in cases})), "cases": cases}


def report(data):
    s = data["summary"]
    counts = s["counts"]
    r = s["recall"]["overall"]
    z = s["nulls"]
    cases = data["cases"]
    n = sum(bool(row["evidence"]) for row in cases)
    confirmed = [row for row in cases if row["evidence"] and row["evidence"]["extra"]]
    return "\n".join([
        "# Does a third matching line strengthen the case?", "",
        "13 December 2026 · Follow-up to the expanded search", "",
        "**No new placement is supported.** Two records still matched after verification, "
        "but the third match in both was the frequent pair a-na. The catalogues identify a letter "
        "and a land-sale contract. Keep this extra check visible to reviewers without making it a mandatory exclusion.", "",
        "## Search beyond the first 38 dossiers", "",
        "For every earlier match, we checked the next numbered line immediately outside each boundary. "
        "We required at least three readable units in that line and an adjacent pair that did not already "
        "match either boundary. A new pair can still be common. Reversed order supplies a comparison "
        "with the same text. It is not a false-positive probability.", "",
        "| Source | Forward windows | Reversed windows |", "|---|---:|---:|",
        *[f"| {name} | {counts[key]['forward']} | {counts[key]['reversed']} |"
          for key, name in (("signs","Current sign codes"),("archive","Archived transliterations"))], "",
        "For full-record inspection we took one- or two-row gaps ranked uniquely first among "
        "possible Gilgamesh positions. In the sign pass we also required a score above the best "
        "competing work, except for two XI 286 comparisons retained as a sensitivity check. "
        "The archive had no normalized-competitor filter.", "",
        f"- {len(cases)} placements were checked against current structured readings. "
        f"{len(s['overlap'])} reused a fragment from the earlier review at a different gap.",
        f"- {n} had a continuous passage with a matching adjacent pair on each boundary.",
        f"- {len(confirmed)} also had a new pair on the immediately neighboring line. "
        f"Both point to printed XI 74a, display row 75. The extra pair a-na occurs in "
        f"{s['a_na']} of {s['readings']:,} retained Gilgamesh witness readings.",
        "- Neither extra XI 286 candidate passed the structured boundary check.", "",
        "## Why the two numerical matches fail", "",
        *[f"- [{row['id']}]({row['source']}) — {row['note']}" for row in confirmed], "",
        "The comparisons can draw the two edges from different Gilgamesh witnesses. A first-place "
        "location within this poem cannot establish that the fragment belongs to the poem. "
        "No photograph or clay edge has been used to propose a join.", "",
        "## Cost on the masked benchmark", "",
        f"Of {r['original_true_flags']} original correct flags, {r['extra_text']} had sufficient "
        f"neighboring text, {r['aligned_reference']} had reference support for at least one such "
        f"line, and **{r['confirmed']} ({r['fraction_retained']:.1%})** added a new matching pair. "
        f"Requiring this would lose {r['lost']} genuine flags. The rule was evaluated after seeing "
        "earlier results. The benchmark covers one- and two-row gaps under the same original folds.", "",
        "| Outcome | Original | With extra requirement |", "|---|---:|---:|",
        f"| Correct flags in 916 answer-present trials | {r['original_true_flags']} | {r['confirmed']} |",
        f"| Wrong flags in 916 answer-present trials | {z['false_flags_before']} | {z['false_flags_after']} |",
        f"| False flags in 916 answer-absent trials | {z['empty_flags_before']} | {z['empty_flags_after']} |", "",
        "Only the originally flagged passages were rechecked. Nothing was promoted to replace a "
        "rejected flag. The remaining false flag was a Cuthaean Legend passage from 1881,0204.219 "
        "at a simulated gap in Tablet VII. The two tests share candidates, and the small number of "
        "wrong flags limits inference about future error rates.", "",
        "## Sources", "",
        "The [eBL editions](https://www.ebl.lmu.de/corpus/L/1/4) supply the reference. The previous "
        "search used the current sign-code export and [Zenodo version 2](https://zenodo.org/records/10018951). "
        "The full live text export was unavailable. All newly inspected records were checked against the "
        "same sign-index snapshot. The interactive dossiers link to each library record. "
        "For each selected object, the follow-up rechecked all qualifying continuous windows at "
        "the selected gap. Both surviving windows also agree with the original sign offsets. "
        "The combined explorer covers 65 placements on 64 objects. IM.77001 appears twice for different gaps.", "",
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--trials", type=Path)
    parser.add_argument("--html", type=Path)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    data = load()
    if args.verify:
        if not args.trials:
            parser.error("--verify requires the prior --trials CSV")
        if json.loads(json.dumps(build(args.verify, args.trials))) != data:
            raise ValueError("Rebuilt checks disagree with snapshot")
    all_cases = combined(data)
    if args.csv:
        survey.cases_csv(args.csv, all_cases["cases"])
    if args.html:
        args.html.write_text(survey.html(all_cases), encoding="utf-8")
    print(report(data), end="")


if __name__ == "__main__":
    main()
