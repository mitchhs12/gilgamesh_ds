"""Reproduce the expanded search dossiers without modifying the April evidence."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

if __package__:
    from . import control_panel, corpus_scan as scan, gap_dossier, gap_leads, gap_search, witnesses, xi_probe
else:
    import control_panel
    import corpus_scan as scan
    import gap_dossier
    import gap_leads
    import gap_search
    import witnesses
    import xi_probe

BASE = control_panel.PANEL.parents[1] / "survey"
SNAPSHOT = BASE / "survey.json"
ZAIA = "https://shanazaia.com/wp-content/uploads/2025/04/zaia_humor_as_pedagogy-jnes-2025.pdf#page=9"


def read(path):
    return json.loads(path.read_bytes())


def brief(text):
    return " ".join(str(text or "").split())


def bibliography(record):
    entries = []
    for ref in record.get("references", []):
        if ref["type"] not in ("EDITION", "DISCUSSION"):
            continue
        doc = ref.get("document", {})
        authors = [a.get("family", "") for a in doc.get("author", []) if a.get("family")]
        title = brief(doc.get("title", ref["id"]))
        citation = " · ".join(filter(None, [ref["type"].title(), ", ".join(authors[:3]),
                                           title, brief(ref.get("pages"))]))
        if citation not in entries:
            entries.append(citation)
    return sorted(entries, key=lambda x: not x.startswith("Edition"))[:3]


def linked(data):
    ids = []
    for key in ("manuscriptAttestations", "uncertainFragmentAttestations"):
        for item in data[key]:
            t = item["text"]
            path = f"{t['genre']}/{int(t['category'])}/{int(t['index'])}"
            if path == "L/1/4":
                raise ValueError("Previously attributed manuscript must be quarantined")
            label = f"{path} · {t['name']}" + (" (uncertain)" if key.startswith("uncertain") else "")
            if label not in ids:
                ids.append(label)
    return ids


def flank_check(search, run, start, length):
    details = []
    extra = 0
    for offset in (-2, -1, length, length + 1):
        i = start + offset
        if not 0 <= i < len(run):
            continue
        line = run[i]
        location = (search.gap.tablet, search.gap.start - 1 + offset)
        refs = search.available(location)
        if not refs or sum(map(bool, line["tokens"])) < 2:
            continue
        pairs = scan.anchors(line["tokens"])
        n = max(len(pairs & scan.anchors(r.tokens)) for r, _ in refs)
        extra += n
        details.append(f"{line['label']} vs row {location[1]} ({n})")
    if not details:
        return None, "No further comparable row within two lines of either edge."
    return extra, "Additional shared pairs by row · " + ", ".join(details) + "."


def best_evidence(record, search):
    """Reread the whole fragment. Selection and scores see no descriptive fields."""
    windows = []
    for run in record["runs"]:
        size = search.gap.width + 2
        for i in range(len(run) - size + 1):
            lines = run[i:i + size]
            if not gap_dossier.standard(lines):
                continue
            candidate, match = gap_dossier._candidate(record["id"], lines, search)
            if match.anchored:
                windows.append((candidate, run, i))
    if not windows:
        return None, "No continuous passage meets both the minimum length and the two shared-pair requirements."
    h, run, start = max(windows, key=lambda row: row[0]["score"])
    seq = h["lines"]
    h["location_rank"] = search.placement(tuple(seq[0]["tokens"]), tuple(seq[-1]["tokens"]))
    h["extra"], details = flank_check(search, run, start, len(seq))
    h["ml"] = None
    return h, details


def split_evidence(record, search):
    """The first printed line is tentatively split. This yields no ordinary placement rank."""
    boundaries = [set().union(*(scan.anchors(r.tokens) for r, _ in search.available(search.gap.boundary(side))))
                  for side in (False, True)]
    options = []
    for run in record["runs"]:
        for a, b in zip(run, run[1:]):
            for hit in xi_probe.cuts(search, [[a, b]], *boundaries):
                cut = hit["cut"]
                ls = [{"label": a["label"] + " (prefix)", "tokens": a["tokens"][:cut]},
                      {"label": a["label"] + " (remainder)", "tokens": a["tokens"][cut:]}, b]
                h, _ = gap_dossier._candidate(record["id"], ls, search)
                h.update(location_rank=None, ml=None, extra=None)
                options.append(h)
    return max(options, key=lambda r: r["score"], default=None), (
        "Exploratory cut within the first line. It has no benchmarked placement rank or ML score.")


def distribution(data):
    forward = [h for h in data["hits"] if not h["reverse"]]
    return {"records": data["records"], "sha256": data["sha256"], "excluded": data["excluded"],
            "duplicates": data["duplicates"], **data["counts"], "gaps": data["gaps"],
            "forward": len(forward), "reverse": len(data["hits"]) - len(forward),
            "unique": len({h["id"] for h in forward}),
            "other_as_good": sum("competitor" in h and h["competitor"]["score"] >= h["score"] for h in forward),
            "ml_rows": sum(h.get("ml") is not None for h in forward),
            "location_first": sum(h.get("location_rank") == 1 for h in forward)}


def primary_hit(data, fid, code):
    return next((x for x in data["hits"] if x["gap"] == code and x["id"] == fid and not x["reverse"]), None)


def build(folder):
    if __package__:
        from . import corpus_priority
    else:
        import corpus_priority
    archive, signs, split = [read(folder / (x + ".json")) for x in ("priority_archive", "priority_signs", "xi_probe")]
    if archive["chapters_sha256"] != signs["chapters_sha256"]:
        raise ValueError("Reference index changed between passes")
    sources = corpus_priority.selections(signs, archive)
    for mode, hits in split.items():
        if hits:
            x = hits[0]
            sources.setdefault(x["id"], []).append({"source": "Split " + mode, "gap": "XI/287",
                                                    "raw_score": x["score"]})
    assessments = read(BASE / "assessments.json")
    if set(assessments) != set(sources):
        raise ValueError("This assessment file is for a different shortlist. Review changed records first.")
    chapters = dict(control_panel.positives())
    refs = witnesses.extract_readings(chapters.items())
    reference = gap_search.Reference(refs, {t: len(ch["lines"]) for t, ch in chapters.items()})
    lookup = {scan.gap_id(g): reference.masked(g) for g in gap_dossier.gaps(chapters)}
    previous = set(gap_leads.lead_ids())
    receipts, cases = {}, []
    for fid, routes in sources.items():
        paths = [folder / "dossiers" / (fid + suffix) for suffix in (".json", ".links.json")]
        receipts[fid] = [scan.hash_file(p) for p in paths]
        raw, links = map(read, paths)
        rec = gap_leads._record(fid, raw)
        if fid in previous:
            raise ValueError("April lead in the new dossier list")
        for code in sorted({r["gap"] for r in routes}):
            selected = [r for r in routes if r["gap"] == code]
            split_mode = selected[0]["source"].startswith("Split ")
            search = lookup[code]
            if split_mode:
                evidence, details = split_evidence(rec, search)
            else:
                evidence, details = best_evidence(rec, search)
            verdict, note = assessments[fid]
            a, b = primary_hit(signs, fid, code), primary_hit(archive, fid, code)
            rival = ""
            if a and not split_mode and a["competitor"]["work"]:
                other = a["competitor"]
                rival = (f"Best other normalized-sign passage · {other['work']}, {other['chapter']}, "
                         f"{other['witness']}, exported rows {other['first']}–{other['last']} "
                         f"({other['score']:.3f}). This is a comparison, not a catalogue attribution.")
            citations = bibliography(raw)
            if fid == "Ni.2869":
                citations.insert(0, "Shana Zaia, Humor as Pedagogy (2025), discussion at note 67")
            case = {k: v for k, v in rec.items() if k != "runs"}
            case.update(tablet=search.gap.tablet, label=scan.line_label(chapters, search.gap),
                        position=search.gap.start, width=search.gap.width, links=linked(links), citations=citations,
                        routes=[r["source"].replace("Split fragment_signs", "Split sign trial")
                                .replace("Split archive_atf", "Split ATF trial") for r in selected],
                        verdict=verdict, note=note, evidence=evidence, neighbors=details, rival=rival,
                        sign_score=a["score"] if a and not split_mode else None,
                        archive_score=b["score"] if b and not split_mode else None,
                        split=split_mode)
            if split_mode:
                case["sign_score" if selected[0]["source"] == "Split fragment_signs" else "archive_score"] = selected[0]["raw_score"]
            cases.append(case)
    checked = [c for c in cases if c["evidence"] and not c["split"]]
    sequences = [(c["id"], tuple(tuple(line["tokens"]) for line in c["evidence"]["lines"])) for c in checked]
    for c, margin in zip(checked, corpus_priority.Ranker().evaluate(sequences), strict=True):
        c["evidence"]["ml"] = margin

    cases.sort(key=lambda r: (r["id"] != "BM.76162", r["verdict"], r["id"]))
    scores = {r["_id"]: r["signs"] for r in read(folder / "fragment_signs.json")}
    old = {r["_id"]: r["signs"] for r in read(folder / "archive_atf.json")}
    overlap = old.keys() & scores.keys()
    summary = {"selected": len(sources), "normal": len(cases)-sum(c["split"] for c in cases),
               "sign_records": signs["records"], "archive_records": archive["records"],
               "archive_overlap": len(overlap), "same_signs": sum(old[k] == scores[k] for k in overlap),
               "comparison": signs["comparison_coverage"], "chapters_sha256": signs["chapters_sha256"],
               "split": {mode: len(hits) for mode, hits in split.items()},
               "signs": distribution(signs), "archive": distribution(archive)}
    return {"summary": summary, "cases": cases, "hashes": receipts}


SURVEY_SHA = "8198e30805d5cd11c501096838a55f77accaf9d05a9772c6ac16d8e57aa4e01f"


def load():
    if scan.hash_file(SNAPSHOT) != SURVEY_SHA:
        raise ValueError("Survey data differ from the frozen review")
    data = read(SNAPSHOT)
    notes = {r["id"]: [r["verdict"], r["note"]] for r in data["cases"]}
    if notes != read(BASE / "assessments.json"):
        raise ValueError("Check the assessment edits before rebuilding the survey")
    return data


def html(data):
    payload = json.dumps({"summary": data["summary"], "cases": data["cases"]},
                         ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return Path(__file__).with_name("survey_explorer.html").read_text(encoding="utf-8").replace(
        "<!--SURVEY_DATA-->", payload)


def cases_csv(path, cases):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["fragment", "tablet", "printed_line", "display_row", "routes", "decision",
                      "current_sign_score", "archived_reading_score", "verified_reading_score",
                      "location_rank", "ml_margin", "adjacent_pairs_beyond_edges", "period", "dimensions",
                      "photo_listed", "catalogue_genres", "links", "assessment", "record"])
        for r in cases:
            e = r["evidence"] or {}
            out.writerow([r["id"], r["tablet"], r["label"], r["position"], " | ".join(r["routes"]),
                          r["verdict"], r["sign_score"], r["archive_score"], e.get("score"),
                          e.get("location_rank"), e.get("ml"), e.get("extra"), r["period"], r["dimensions"],
                          r["has_photo"], " | ".join(r["genres"]), " | ".join(r["links"]), r["note"], r["source"]])


def survey_csv(path, summary):
    other = {g["gap"]: g for g in summary["archive"]["gaps"]}
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["tablet", "display_start", "printed_range", "width", "reference_edges",
                      "sign_pair_edges", "sign_windows", "sign_reversed", "atf_pair_edges",
                      "atf_windows", "atf_reversed"])
        for g in summary["signs"]["gaps"]:
            atf = other[g["gap"]]
            out.writerow([*g["gap"].split("/"), g["printed"], g["width"], g["edges"], g["pair_edges"],
                          g["forward"], g["reverse"], atf["pair_edges"], atf["forward"], atf["reverse"]])


def matches_csv(path, folder, data):
    """Export all screen hits, including negative controls, without source transliterations."""
    ids = {r["id"] for r in data["cases"]}
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["source", "direction", "fragment", "tablet", "display_row", "printed_line",
                      "width", "before", "after", "score", "left", "right", "left_ref", "right_ref",
                      "ml_margin", "fusion", "location_rank_when_checked", "other_work", "other_chapter",
                      "other_witness", "other_score", "fragment_in_dossiers"])
        for tag in ("signs", "archive"):
            src = read(folder / ("priority_" + tag + ".json"))
            if distribution(src) != data["summary"][tag]:
                raise ValueError("Screen does not match the saved survey")
            labels = {row["gap"]: row["printed"] for row in src["gaps"]}
            for h in src["hits"]:
                alt = h.get("competitor", {})
                out.writerow([tag, "reverse" if h["reverse"] else "forward", h["id"],
                              *h["gap"].split("/"), labels[h["gap"]], h["width"], h["before"], h["after"],
                              h["score"], h["left"], h["right"], h["left_ref"], h["right_ref"],
                              h.get("ml"), h.get("fusion"), h.get("location_rank"), alt.get("work"),
                              alt.get("chapter"), alt.get("witness"), alt.get("score"), h["id"] in ids])


def findings(data):
    s, cases = data["summary"], data["cases"]
    signs, atf = s["signs"], s["archive"]
    checked = [r for r in cases if not r["split"] and r["evidence"]]
    counts = Counter(r["verdict"] for r in cases)
    lines = [
        "# Searching beyond the April Gilgamesh shortlist", "",
        "12 December 2026 · Standard Babylonian edition · Exploratory research", "",
        f"**No proposed restoration survived review.** The search brought {len(cases)} new records "
        f"to the desk review. {counts['Competing attribution']} had competing attributions or "
        "catalogue evidence pointing to another genre. One failed the reading check with its genre "
        "still uncertain. Two retained weak textual overlap. None of the 17 April leads was reused.",
        "", "## Three findings worth inspecting", "",
        "1. **Tablet VIII 144.** [BM.76162](https://www.ebl.lmu.de/library/BM.76162) led the sign, "
        "transliteration and ML rankings for this gap. The two surviving boundaries of "
        "[BM.36909](https://www.ebl.lmu.de/library/BM.36909) contain only two retained units each. "
        "The candidate shares šab-ba within a longer word and a-na, which occurs in 279 of the 4,615 "
        "reference readings. The continuation differs. The one additional matching pair is a-na again. "
        "The structured script period and prose description differ. This is too little evidence to "
        "insert the intervening line into the poem.",
        "2. **Tablet XI 286.** The strongest ordinary match, "
        "[K.3333](https://www.ebl.lmu.de/library/K.3333), has editions in Oppenheim’s and Butler’s studies "
        "of dream rituals. Its next words diverge from the epic. ML selected "
        "[K.6302](https://www.ebl.lmu.de/library/K.6302), a bilingual passage whose best placement was "
        "elsewhere. The [edition](https://www.ebl.lmu.de/corpus/L/1/4/SB/XI) places 286 in part of a "
        "physical line. A second search allowed a cut within that line. Its leaders were "
        "[K.2836](https://www.ebl.lmu.de/library/K.2836), associated with a Nergal prayer, and "
        "[K.13228](https://www.ebl.lmu.de/library/K.13228), edited as the *King of Battle*. "
        "This split-line search has no calibrated success rate.",
        "3. **Tablet II 251.** [Ni.2869](https://www.ebl.lmu.de/library/Ni.2869) mentions Enkidu. "
        "Both boundaries matched the same šu₂-nu ending. The structured link check returned no attribution. "
        f"[Zaia’s published discussion at note 67]({ZAIA}) identifies it as a witness to the *Letter "
        "of Gilgamesh*, a separate composition. This is a useful negative control for future studies.",
        "", "## Search coverage", "",
        "The April reference supplies 67 marked gaps. Only 38 have retained readings on both sides. "
        "Only 19 one- or two-row gaps have an adjacent pair of retained units on both sides, the "
        "minimum for the main search. All 19 are one-row gaps. Longer gaps were counted separately as "
        "exploratory matches and did not enter the main ranking.", "",
        "| Pass | Unique records | Quarantined | Screened | Eligible three-line run | Forward windows | Reversed windows | Distinct forward IDs |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for label, p in [("Current sign codes", signs), ("2023 transliterations", atf)]:
        lines.append(f"| {label} | {p['records']:,} | {len(p['excluded'])} | {p['screened']:,} | "
                     f"{p['has_triple']:,} | {p['forward']:,} | {p['reverse']:,} | {p['unique']:,} |")
    lines += [
        "", f"The exports share {s['archive_overlap']:,} identifiers. Their counts must not be added. "
        f"{s['same_signs']:,} shared records had identical sign strings. The sign export omits "
        "some physical boundaries, can include restorations and can encode one reading with several "
        "identifiers. Its three-line runs are provisional. The archive supplied 23,289 rows including "
        "a duplicate entry for K.5808 with identical fields, counted once. The current full ATF endpoint "
        "timed out twice, after 120 and 300 seconds. Only the sign-code pass covers the full current "
        "index. Neither pass recreates the April 36,158-record snapshot.",
        "", "## Why a high score was insufficient", "",
        "For each gap the search required a shared adjacent pair at both immediate boundaries, "
        "with the correct number of intervening rows and at least three units per candidate row. "
        "Both edges were scored against individual witnesses using the original gap matcher. "
        "The geometric mean ignores the proposed interior. Reversing the order gave nearly as many "
        "windows, so raw overlaps cannot be treated as discoveries. Counts are repeated windows across "
        "all gap widths. Reversal is a diagnostic and does not estimate a false-positive probability.",
        "", f"The competing-text pass used {s['comparison']['rows']:,} exported rows from "
        f"{s['comparison']['chapters']} other chapters. A different work offered an equal or higher "
        f"normalized score in {signs['other_as_good']:,} of {signs['forward']:,} windows "
        f"({signs['other_as_good']/signs['forward']:.1%}). This comparison uses the same spacing "
        "within one manuscript and excludes the query museum stem. Editorial restorations, missing "
        "physical divisions and incomplete catalogue coverage limit the comparison.",
        "", f"The earlier learned ranker evaluated {atf['ml_rows']} forward archive windows. It used "
        "cleaned reading tokens and weighted the interior and boundaries equally. A reciprocal-rank "
        "combination selected additional candidates. Its margins measure resemblance to Gilgamesh in "
        "the training sample and do not establish a location. The three rankings use related data.",
        "", f"The leading sign, reading and ML candidates per eligible gap yielded {s['normal']} "
        "distinct records. Two alternative line-division leaders brought the total to 38. All 38 "
        "received fresh structured record and corpus-link checks. Only one returned a structured "
        "edition link. Catalogue notes and bibliography supplied important additional evidence. "
        f"Of the {s['normal']} ordinary records, {len(checked)} retained two-sided pairs on continuous "
        f"lines and {sum(c['evidence']['location_rank']==1 for c in checked)} had this as the unique "
        "best Gilgamesh position. Even a uniquely best position among Gilgamesh placements does not "
        "establish that a fragment belongs to the epic.",
        "", f"Measurements were available for {sum(r['dimensions'] != 'Not recorded' for r in cases)} "
        f"records and {sum(bool(r['has_photo']) for r in cases)} listed photographs. Physical checks "
        "used the catalogue, numbering, changes of surface, column breaks and rulings. No photographs "
        "were copied, no clay edges were compared, and no physical join was established.",
        "", "## Recommendation", "",
        "Do not add these readings to the reconstruction. For the next search, require an additional "
        "distinctive sequence outside the two matching edges and measure the resulting loss of recall "
        "on masked passages. Keep Ni.2869 and K.3333 as known confounders. A complete, versioned set of "
        "current transliterations would allow the other sign matches to undergo the same direct checks.",
        "", "## Sources and reproducibility", "",
        "The [Electronic Babylonian Library corpus](https://www.ebl.lmu.de/corpus/L/1/4) supplies the "
        "reference. Public [fragment signs](https://www.ebl.lmu.de/api/fragments/all-signs) and "
        "[chapter signs](https://www.ebl.lmu.de/api/corpus/all-signs) were retrieved on 12 December 2026. "
        "The archival source is [Cobanoglu et al., Transliterated Fragments, version 2](https://zenodo.org/records/10018951). "
        "The [project’s export example](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments) "
        "describes the separate live text feed. Each dossier links to the corresponding edition. "
        "These are research assessments, without independent expert adjudication.",
        "", "Use `python3 -B -S scripts/survey.py` to replay this summary from the saved evidence. "
        "The protocol and instructions for rebuilding from the full source files are in "
        "`data/survey/README.md`.", "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path, help="Rebuild the dossier data from the supplied local survey directory")
    parser.add_argument("--html", type=Path)
    parser.add_argument("--cases", type=Path)
    parser.add_argument("--gaps", type=Path)
    parser.add_argument("--matches", type=Path, help="Include all forward and reverse windows with --verify")
    opts = parser.parse_args()
    if opts.matches and not opts.verify:
        parser.error("The complete window export requires the full run directory via --verify")
    paths = [p.resolve() for p in (opts.html, opts.cases, opts.gaps, opts.matches) if p]
    if len(set(paths)) != len(paths):
        parser.error("Output paths must differ")
    data = load()
    if opts.verify:
        rebuilt = json.loads(json.dumps(build(opts.verify)))
        if rebuilt != data:
            raise ValueError("Survey changed. Review input hashes and predictions.")
    if opts.html:
        opts.html.write_text(html(data), encoding="utf-8")
    if opts.cases:
        cases_csv(opts.cases, data["cases"])
    if opts.gaps:
        survey_csv(opts.gaps, data["summary"])
    if opts.matches:
        matches_csv(opts.matches, opts.verify, data)
    print(findings(data), end="")


if __name__ == "__main__":
    main()
