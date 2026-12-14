"""Inspect the saved edition's gaps with complete public readings of the 17 April leads."""

import argparse
import csv
from itertools import groupby
import json
from pathlib import Path

if __package__:
    from . import assemble, control_panel, gap_leads, gap_search, rediscover, witnesses
else:
    import assemble
    import control_panel
    import gap_leads
    import gap_search
    import rediscover
    import witnesses


def printed(number):
    if "start" in number:
        return printed(number["start"]) + "–" + printed(number["end"])
    prefix = number.get("prefixModifier")
    return ((prefix + "+" if prefix else "") + str(number["number"])
            + ("′" if number.get("hasPrime") else "") + (number.get("suffixModifier") or ""))


def reconstruction(line):
    variants = line["variants"]
    return assemble.extract_reconstruction(variants[0]["reconstruction"]) if variants else ""


def gaps(chapters):
    for name, chapter in chapters.items():
        rows = chapter["lines"]
        for missing, run in groupby(enumerate(rows, 1),
                                    lambda x: assemble.classify_line(reconstruction(x[1])) == "missing"):
            if missing:
                positions = [i for i, row in run]
                yield gap_search.Gap(name, positions[0], len(positions))


def warnings(gap, lines, retained):
    if gap.tablet == "XI" and gap.start == 287:
        return ("K.2252 vi 6a, 6b and 7a. The editor infers a division within physical line 6. "
                "The proposed restoration and comparison with XI 296 are excluded. Treat a "
                "three-row alignment as exploratory.")
    notes = []
    if retained:
        notes.append("At least one manuscript has retained units inside this interval.")
    start, end = gap.start - 1, gap.start + gap.width
    segment = lines[max(0, start - 1):end]
    numbers = [line["number"] for line in segment]
    if (any("start" in n for n in numbers)
            or any(y["number"] != x["number"] + 1 for x, y in zip(numbers, numbers[1:]))):
        notes.append("Printed numbering is discontinuous or spans a range. The physical width is uncertain.")
    if any((e["line"].get("lineNumber") or {}).get("suffixModifier")
           for line in segment for v in line["variants"] for e in v["manuscripts"]):
        notes.append("Some manuscript rows are subdivisions of one line.")
    if gap.width > 2:
        notes.append("This interval exceeds the widths tested in the benchmark.")
    return " ".join(notes)


def windows(item, width):
    for run in item["runs"]:
        for i in range(len(run) - width - 1):
            yield run[i:i + width + 2]


def standard(lines):
    return len(lines) in (3, 4) and all(sum(map(bool, line["tokens"])) >= 3 for line in lines)


def _candidate(fid, lines, search):
    before = tuple(lines[0]["tokens"])
    after = tuple(lines[-1]["tokens"])
    evidence = search.match(before, after)
    result = {"id": fid, "lines": lines, "score": evidence.score, "eligible": standard(lines),
              "flag": False}
    for side, edge in (("left", evidence.left), ("right", evidence.right)):
        result[side] = round(edge.score, 8)
        result[side + "_bigram"] = edge.bigram
        result[side + "_ref"] = ({"witness": edge.witness, "tokens": edge.tokens}
                                 if edge.witness else None)
    return result, evidence


def compare(search, leads):
    """Keep one best alignment per record but check uniqueness across all windows."""
    candidates = [_candidate(r["id"], lines, search) for r in leads
                  for lines in windows(r, search.gap.width)]
    candidates.sort(key=lambda p: (-p[0]["score"], -p[0]["eligible"],
                                   -max(p[0]["left"], p[0]["right"]), p[0]["id"]))
    if candidates:
        first, match = candidates[0]
        runner_up = candidates[1][0]["score"] if len(candidates) > 1 else 0
        first["flag"] = first["eligible"] and gap_search.reviewable(
            search, tuple(first["lines"][0]["tokens"]), tuple(first["lines"][-1]["tokens"]),
            match, runner_up)
    best = {}
    for record, _ in candidates:
        if record["id"] not in best:
            best[record["id"]] = dict(record, alternatives=[])
        best[record["id"]]["alternatives"].append(record)
    return list(best.values()), len(candidates), sum(r["eligible"] for r, _ in candidates)


def split_sensitivity(search, leads):
    """XI 286 only. Split the first numbered line at every feasible retained-unit boundary.

    This separate check does not issue flags. A physical 6a/6b split was not benchmarked.
    """
    counts = {"cuts": 0, "joint": 0, "anchored": 0}
    for lead in leads:
        for first, second in windows(lead, 0):
            left, right = tuple(first["tokens"]), tuple(second["tokens"])
            if sum(map(bool, right)) < 3:
                continue
            for j in range(3, len(left)):
                if not left[j - 1] or sum(map(bool, left[:j])) < 3 or not any(left[j:]):
                    continue
                result = search.match(left[:j], right)
                counts["cuts"] += 1
                counts["joint"] += result.score > 0
                counts["anchored"] += result.anchored
    return counts


def run():
    leads = gap_leads.load()
    chapters = dict(control_panel.positives())
    raw = witnesses.extract_readings(chapters.items())
    # Fail closed if a future candidate becomes part of the reference edition.
    stems = {witnesses._identity(m)[1] for d in chapters.values() for m in d["manuscripts"]}
    if any(x["id"] == stem or x["id"].startswith(stem + ".") for x in leads for stem in stems):
        raise ValueError("Lead may share a reference museum stem")
    ref = gap_search.Reference(raw, {t: len(ch["lines"]) for t, ch in chapters.items()})

    def readings(t, i):
        return [{"witness": r.witness, "tokens": r.tokens}
                for r, _ in ref.by_location.get((t, i), ())]

    dossiers = []
    for gap in gaps(chapters):
        t, start, width = gap.tablet, gap.start, gap.width
        rows = chapters[t]["lines"]
        end = start + width - 1
        label = printed(rows[start - 1]["number"])
        if width > 1:
            label += "–" + printed(rows[end - 1]["number"])
        retained = sum(sum(map(bool, x["tokens"])) for i in range(start, end + 1) for x in readings(t, i))
        search = ref.masked(gap)
        results, tested, eligible = compare(search, leads)
        d = {"tablet": t, "start": start, "width": width, "label": label, "retained": retained,
             "caution": warnings(gap, rows, retained), "before": readings(t, start - 1),
             "after": readings(t, end + 1), "left_text": reconstruction(rows[start - 2]) if start > 1 else "",
             "right_text": reconstruction(rows[end]) if end < len(rows) else "",
             "results": results, "tested": tested, "eligible": eligible}
        if t == "XI" and label == "286":
            d["split"] = split_sensitivity(search, leads)
        dossiers.append(d)
    return dossiers, leads


def html(dossiers, leads):
    template = Path(__file__).with_name("gap_explorer.html").read_text(encoding="utf-8")
    payload = json.dumps({"gaps": dossiers, "leads": leads}, ensure_ascii=False, separators=(",", ":"))
    return template.replace("<!--GAP_DATA-->", payload.replace("<", "\\u003c"))


def export(path, dossiers, leads):
    """One row per gap and lead, including records lacking sufficient continuous text."""
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["tablet", "printed_line", "display_start", "width", "retained_in_gap", "fragment",
                      "status", "first_line", "last_line", "left", "right", "score", "left_pair",
                      "right_pair", "left_witness", "right_witness", "benchmark_shape", "flag", "source"])
        for gap in dossiers:
            by_id = {x["id"]: x for x in gap["results"]}
            for lead in leads:
                x = by_id.get(lead["id"])
                if not (gap["before"] and gap["after"]):
                    status = "missing reference boundary"
                elif not x:
                    status = "no continuous window"
                elif x["flag"]:
                    status = "review"
                elif not x["score"]:
                    status = "no joint overlap"
                elif not x["eligible"]:
                    status = "outside benchmark shape"
                else:
                    status = "below review rule"
                out.writerow([gap["tablet"], gap["label"], gap["start"], gap["width"],
                              gap["retained"], lead["id"], status] +
                             ([x["lines"][0]["label"], x["lines"][-1]["label"], x["left"], x["right"],
                               x["score"], x["left_bigram"], x["right_bigram"],
                               (x["left_ref"] or {}).get("witness", ""),
                               (x["right_ref"] or {}).get("witness", ""), x["eligible"], x["flag"]]
                              if x else [""] * 11) + [lead["source"]])


def _pct(n, total):
    return f"{n:,}/{total:,} ({n/total:.1%})" if total else "—"


def benchmark_report(cases):
    n = len(cases)
    supported = [c for c in cases if c["supported_edges"] == 2]
    naturally_blank = [c for c in supported if not c["indexed_interior_rows_before_mask"]]
    found = sum(c["joint_top10"] for c in cases)
    lines = [
        "## Could the system rediscover known passages?", "",
        f"The test used {n:,} trials from {len({c['group'] for c in cases})} inferred manuscript groups "
        "across all twelve tablets. In each trial the correct fragment had to rank in the first ten "
        "of 100 candidates, and its correct location had to rank in the first ten across all twelve tablets. "
        f"Both happened in **{_pct(found, n)}** overall. When both reference boundaries were present, "
        f"the rate was **{_pct(found, len(supported))}**. The matcher abstained on the other "
        f"{n-len(supported)} trials.", "",
        "| Hidden rows | Trials | Both boundaries present | Correct fragment first | Correct location first | Both first | Both top ten |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    subsets = [("One", [r for r in cases if r["width"] == 1]),
               ("Two", [r for r in cases if r["width"] == 2]), ("All", cases)]
    for name, subset in subsets:
        top = sum(x["candidate_rank"] == 1 for x in subset)
        placed = sum(x["position_rank"] == 1 for x in subset)
        joint = sum(x["candidate_rank"] == x["position_rank"] == 1 for x in subset)
        lines.append(f"| {name} | {len(subset)} | {sum(x['supported_edges']==2 for x in subset)} | "
                     f"{top} | {placed} | {joint} | {sum(x['joint_top10'] for x in subset)} |")
    lines += [
        "", f"Of the {len(supported)} supported trials, {len(naturally_blank)} already had no indexed reading "
        "in the interior after removing the held-out groups, before masking other copies. Both ranks were "
        f"in the top ten for {_pct(sum(x['joint_top10'] for x in naturally_blank), len(naturally_blank))} "
        "of that smaller subset.", "",
        "### Candidate retrieval from a fixed pool", "",
        "All methods use the same two candidate lines. The whole-tablet comparator ignores position. "
        "The ordered matcher requires overlap on both sides. Reversing the flanks tests whether their "
        "order matters. Zero scores count as misses and ties receive the last tied rank.", "",
        "| Method | First | Top ten | Top ten with both boundaries present |",
        "|---|---:|---:|---:|",
    ]
    for k, title in [("tablet_rank", "Whole-tablet term containment"), ("reversed_rank", "Reversed boundaries"),
                     ("candidate_rank", "Ordered boundaries")]:
        hits = sum(bool(x[k]) and x[k] <= 10 for x in cases)
        local = sum(bool(x[k]) and x[k] <= 10 for x in supported)
        lines.append(f"| {title} | {sum(x[k]==1 for x in cases)} | {_pct(hits, n)} | "
                     f"{_pct(local, len(supported))} |")
    lines += [
        "", "The position-free method retrieved more top-ten candidates overall. It cannot indicate "
        "where a candidate fits. The gap matcher is useful as a second step when both edges survive.", "",
        "### What if the correct answer is absent?", "",
        "The conservative rule requires a shared adjacent token pair on each side, a unique best "
        "candidate at this gap and a unique best location across the twelve tablets. For the empty "
        "control we replaced the correct passage with another wrong-location Gilgamesh passage.", "",
        "| Candidate evidence | Correct flags | Wrong flags | Abstentions | False flags with answer removed |",
        "|---|---:|---:|---:|---:|",
    ]
    for prefix, label in [("", "All retained boundary tokens"), ("thin_", "Three nearest tokens per side")]:
        good, bad = (sum(x[prefix+"flag"] == flag for x in cases) for flag in ("true", "false"))
        empty = sum(x[prefix+"empty_flag"] for x in cases)
        lines.append(f"| {label} | {good} | {bad} | {n-good-bad} | {_pct(empty, n)} |")
    lines += [
        "", "Clipping the flanks was a follow-up prompted by the short candidate readings. "
        f"Joint top-ten recovery fell to {_pct(sum(x['thin_joint_top10'] for x in cases), n)}. "
        "A rare false flag in a 100-item experiment can become common in a much larger search.",
        "", "### How the blind test works", "",
        "Three- and four-row snippets supplied one or two hidden rows plus a readable line on each side. "
        "All rows had at least three retained tokens. A five-fold split removed whole manuscript groups, "
        "including the candidate’s other passages. The test also removed the hidden rows across all copies. "
        "It excluded reconstructions, translations and notes. Positions do not overlap within a width, "
        "but trials of different widths can overlap and reuse witnesses and controls.", "",
        "Control preparation excluded duplicate interiors before the trial. Each candidate pool "
        "contained the correct passage, 49 wrong-position Gilgamesh snippets from "
        "the held-out fold and 50 snippets from other works. Controls were chosen by boundary length "
        "and break counts. The score is the geometric mean of two weighted Dice similarities based on "
        "single tokens, adjacent pairs and triples. Each side uses its best individual witness. "
        "The location test scans every legal display position of the specified width. "
        "This experiment assumes a fragment spans both edges. It cannot independently verify the "
        "words inside the interval, infer a physical join or establish precision for the original corpus.",
    ]
    return lines


def report(dossiers, leads, cases):
    supported = [g for g in dossiers if g["before"] and g["after"]]
    flags = [(g, r) for g in dossiers for r in g["results"] if r["flag"]]
    xi = next(g for g in dossiers if "split" in g)
    split = xi["split"]
    weak = [r for r in xi["results"] if r["score"]]
    examples = [(lead, lines) for lead in leads for lines in windows(lead, 1) if standard(lines)]
    lines = [
        "# A search for fragments spanning gaps in Gilgamesh", "",
        f"**{len(flags)} review flags** across {len(dossiers)} marked gaps and {len(leads)} April leads. "
        "Only four leads supplied a continuous passage meeting the minimum length. This result leaves "
        "the other fragments unresolved and establishes no restoration.",
        "", "## Tablet XI, printed line 286", "",
        "This is display row 287 of the saved [Tablet XI edition](https://www.ebl.lmu.de/corpus/L/1/4/SB/XI). "
        "In [K.2252](https://www.ebl.lmu.de/library/K.2252), the neighboring rows correspond to column vi, "
        "6a, 6b and 7a. The editor infers a division within physical line 6. The reference to XI 296 "
        "and the suggested restoration in the note were excluded from scoring. The public display checked "
        "on 12 December 2026 still has no retained reading for 6b under the same extraction.", "",
        f"Of {xi['tested']} continuous three-row windows, {xi['eligible']} met the minimum token requirement. "
        f"All four qualifying windows scored zero. The {len(weak)} fragments below had nonzero "
        "overlap only in windows that fell short of the minimum length. "
        "Each shared only one isolated unit per side. None matched an adjacent pair on both sides.", "",
        "| Fragment | Shared before | Shared after | Joint similarity |",
        "|---|---|---|---:|",
    ]
    for row in weak:
        def shared(key, idx):
            terms = set(row[key + "_ref"]["tokens"]) & set(row["lines"][idx]["tokens"])
            return ", ".join(sorted(terms - {""}))
        lines.append(f"| {row['id']} | {shared('left',0)} | {shared('right',-1)} | {row['score']:.3f} |")
    lines.extend([
        "", "A separate exploratory check allowed the first physical line to contain both the left "
        "boundary and part of the proposed interior. It tried every split with three or more retained "
        "units before it, at least one after it and three or more in the next line. "
        f"Of {split['cuts']} cuts, {split['joint']} gave any two-sided overlap and "
        f"{split['anchored']} shared adjacent pairs on both sides. The simulated benchmark did not test this layout.",
        "", "## What the 17 fragments can test", "",
        f"The April edition has {len(dossiers)} runs of {sum(g['width'] for g in dossiers)} display rows "
        "without alphabetic text in the first reconstructed variant. "
        f"{sum(g['retained']>0 for g in dossiers)} runs still contain retained manuscript tokens. "
        f"Only {len(supported)} runs have any retained reading at both immediate edges. "
        f"The pilot made {sum(g['tested'] for g in supported):,} comparisons against those runs. "
        f"Only {sum(g['eligible'] for g in supported)} met the simulated trial shape, reusing the same "
        f"four windows across {sum(g['width']==1 for g in supported)} single-row gaps. "
        "A missing boundary produces an abstention. Printed line ranges and subdivisions can make the physical "
        "width uncertain.", "",
        "The following passages meet the minimum of three retained tokens in each row for a one-row gap. "
        "None of the leads supplies four such consecutive rows for a two-row gap. A catalogue description "
        "can suggest a competing genre. The ranker uses only the cleaned boundary text.", "",
        "| Fragment | Interior line | Readable units before / inside / after | Catalogue context |",
        "|---|---|---|---|",
    ])
    for item, window in examples:
        counts = " / ".join(str(sum(map(bool, line["tokens"]))) for line in window)
        description = (" · ".join(item["genres"]) or item["description"]).replace("|", " ")
        lines.append(f"| [{item['id']}]({item['source']}) | {window[1]['label']} | {counts} | {description} |")
    lines += [
        "", "A physical ruling, change of side or column, or discontinuous numbering ends a passage. "
        "Unreadable rows stay in place. The explorer includes every window for inspection. The CSV reports "
        "the highest score per gap and lead, even if the best window is short. A window outside the "
        "benchmark’s shape cannot trigger the conservative review flag.", "",
        *benchmark_report(cases), "", "## Scope and replay", "",
        "The [Electronic Babylonian Library](https://www.ebl.lmu.de/corpus/L/1/4) supplies the editions. "
        "The analysis combines the saved April reference with selected readings from the public records "
        "of the 17 leads from April, accessed on 12 December 2026. No photographs were copied. "
        "The search did not rerun the entire Fragmentarium. The next useful input is a wider set of "
        "continuous, well-preserved transliterations. Grammatical, narrative and physical compatibility "
        "still require specialist review.", "",
        "Run `python3 -B -S scripts/gap_dossier.py --benchmark` in the working repository. "
        "Use `--html`, `--csv` and `--trials` with separate file paths for the interactive gap "
        "dossier, lead comparisons and individual rediscovery trials. The sampling rules and source "
        "fingerprints are in `data/gaps/`.", "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Offline, unblinded evidence browser")
    parser.add_argument("--csv", type=Path, help="One comparison for every gap and lead")
    parser.add_argument("--benchmark", action="store_true", help="Run rediscovery and print the full report")
    parser.add_argument("--trials", type=Path, help="Write individual trials and print the full report")
    args = parser.parse_args()
    paths = [p.resolve() for p in (args.html, args.csv, args.trials) if p]
    if len(set(paths)) != len(paths):
        parser.error("Output paths must be distinct")
    dossiers, leads = run()
    if args.html:
        args.html.write_text(html(dossiers, leads), encoding="utf-8")
    if args.csv:
        export(args.csv, dossiers, leads)
    if args.benchmark or args.trials:
        cases = rediscover.run()
        if args.trials:
            rediscover.write_csv(args.trials, cases)
        print(report(dossiers, leads, cases), end="")
    else:
        flags = sum(row["flag"] for gap in dossiers for row in gap["results"])
        print(f"{len(dossiers)} gaps, {len(leads)} leads, {flags} review flags")


if __name__ == "__main__":
    main()
