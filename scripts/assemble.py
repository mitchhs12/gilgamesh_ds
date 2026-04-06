"""
Assemble the Epic of Gilgamesh from fetched eBL API data.

Parses raw JSON display data for all Standard Babylonian tablets (I-XII),
extracts reconstructed transliterations and English translations,
identifies gaps, and produces a readable composite text.

Reports two-tier completeness:
  - "Directly attested" = text readable on clay (no brackets)
  - "Reconstructed"     = scholarly restoration [in brackets]
  - "Missing"           = full lacunae, no reconstruction at all
"""

import json
import re
from pathlib import Path

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"
OUTPUT_DIR = Path(__file__).parent.parent / "output"

SB_TABLETS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

TABLET_TITLES = {
    "I": "He Who Saw the Deep",
    "II": "The Coming of Enkidu",
    "III": "Preparations for the Journey",
    "IV": "The Journey to the Cedar Forest",
    "V": "The Combat with Humbaba",
    "VI": "Ishtar and the Bull of Heaven",
    "VII": "The Death of Enkidu",
    "VIII": "The Mourning of Enkidu",
    "IX": "The Wanderings of Gilgamesh",
    "X": "At the Edge of the World",
    "XI": "The Flood",
    "XII": "Enkidu and the Netherworld",
}


def load_chapter(stage: str, name: str) -> dict | None:
    """Load a chapter's JSON data from the raw directory."""
    stage_clean = stage.replace(" ", "_")
    name_clean = name.replace("/", "_").replace("\u2081", "1").replace("\u2082", "2").replace("\u2083", "3")
    filepath = RAW_DIR / f"{stage_clean}_{name_clean}.json"
    if filepath.exists():
        return json.loads(filepath.read_text())
    return None


def extract_reconstruction(tokens: list) -> str:
    """Extract readable transliteration from reconstruction tokens."""
    parts = []
    for token in tokens:
        token_type = token.get("type", "")
        value = token.get("value", "")

        if token_type == "LanguageShift":
            continue
        if token_type == "MetricalFootSeparator":
            continue
        if token_type == "Caesura":
            continue
        if token_type in ("BrokenAway", "PerhapsBrokenAway"):
            parts.append(value)
            continue
        if token_type == "UnknownNumberOfSigns":
            parts.append("...")
            continue

        parts.append(value)

    text = " ".join(parts)
    text = re.sub(r"\s+", " ", text)
    text = text.strip()
    return text


def extract_translation(translations: list, lang: str = "en") -> str:
    """Extract English translation from translation entries."""
    for entry in translations:
        if entry.get("language") == lang:
            parts = entry.get("parts", [])
            return " ".join(p.get("text", "") for p in parts).strip()
    return ""


def classify_line(recon_text: str) -> str:
    """Classify a line's completeness status.

    Returns one of:
      complete      — directly attested, no brackets
      partial       — at least half directly attested
      fragmentary   — mostly reconstructed (brackets)
      reconstructed — entirely in brackets
      missing       — full lacuna, no reconstruction
    """
    if not recon_text or recon_text == "...":
        return "missing"

    in_bracket = 0
    out_bracket = 0
    depth = 0
    for ch in recon_text:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth = max(0, depth - 1)
        elif ch.isalpha():
            if depth > 0:
                in_bracket += 1
            else:
                out_bracket += 1

    total = in_bracket + out_bracket
    if total == 0:
        return "missing"
    if in_bracket == 0:
        return "complete"
    if out_bracket == 0:
        return "reconstructed"
    ratio = out_bracket / total
    if ratio >= 0.5:
        return "partial"
    return "fragmentary"


def process_tablet(name: str) -> dict:
    """Process a single Standard Babylonian tablet."""
    data = load_chapter("Standard Babylonian", name)
    if not data:
        return {"name": name, "lines": [], "error": "Data not found"}

    lines = []
    for line_data in data.get("lines", []):
        number_info = line_data.get("number", {})
        line_num = number_info.get("number", "?")
        line_type = number_info.get("type", "")

        variants = line_data.get("variants", [])
        recon_text = ""
        if variants and variants[0].get("reconstruction"):
            recon_text = extract_reconstruction(variants[0]["reconstruction"])

        trans_text = extract_translation(line_data.get("translation", []))
        status = classify_line(recon_text)

        lines.append({
            "number": line_num,
            "type": line_type,
            "transliteration": recon_text,
            "translation": trans_text,
            "status": status,
        })

    return {"name": name, "lines": lines}


def compute_stats(tablet: dict) -> dict:
    """Compute two-tier completeness statistics for a tablet."""
    lines = tablet["lines"]
    total = len(lines)
    if total == 0:
        return {"total": 0, "complete": 0, "partial": 0, "reconstructed": 0,
                "fragmentary": 0, "missing": 0,
                "pct_attested": 0.0, "pct_reconstructed": 0.0, "pct_missing": 0.0}

    counts = {"complete": 0, "partial": 0, "reconstructed": 0, "fragmentary": 0, "missing": 0}
    for line in lines:
        status = line.get("status", "missing")
        counts[status] = counts.get(status, 0) + 1

    # Directly attested = complete lines (no brackets at all)
    attested = counts["complete"]
    # Partially attested = partial + fragmentary (mix of brackets and direct)
    partially = counts["partial"] + counts["fragmentary"]
    # Fully reconstructed = entirely in brackets
    reconstructed = counts["reconstructed"]
    # Missing = full lacuna
    missing = counts["missing"]

    pct_attested = (attested / total * 100) if total > 0 else 0.0
    pct_reconstructed = ((attested + partially + reconstructed) / total * 100) if total > 0 else 0.0
    pct_missing = (missing / total * 100) if total > 0 else 0.0

    return {
        "total": total, **counts,
        "attested": attested,
        "partially": partially,
        "reconstructed_only": reconstructed,
        "pct_attested": pct_attested,
        "pct_reconstructed": pct_reconstructed,
        "pct_missing": pct_missing,
    }


def format_tablet(tablet: dict, stats: dict) -> str:
    """Format a single tablet for the output document."""
    name = tablet["name"]
    title = TABLET_TITLES.get(name, "")
    attested = stats["attested"]
    partially = stats["partially"]
    recon = stats["reconstructed_only"]
    missing = stats["missing"]
    total = stats["total"]

    header = f"""
{'=' * 72}
  TABLET {name} \u2014 "{title}"
  Lines: {total}
  Directly attested:    {attested:>4} ({stats['pct_attested']:.0f}%)  \u2588 readable on clay
  Partially attested:   {partially:>4}        \u2593 mix of direct + [brackets]
  Fully reconstructed:  {recon:>4}        \u2591 entirely [scholarly restoration]
  Missing (lacunae):    {missing:>4}        \u2581 no text at all
{'=' * 72}
"""

    body_lines = []
    prev_had_content = True

    for line in tablet["lines"]:
        num = line["number"]
        translit = line["transliteration"]
        trans = line["translation"]
        status = line["status"]

        if status == "missing":
            if prev_had_content:
                body_lines.append("")
                body_lines.append(f"    [LACUNA \u2014 line {num} missing]")
                body_lines.append("")
            else:
                for j in range(len(body_lines) - 1, -1, -1):
                    if body_lines[j].startswith("    [LACUNA"):
                        marker = body_lines[j]
                        if "lines" in marker and "\u2013" in marker:
                            start = marker.split("lines ")[1].split("\u2013")[0]
                        elif "line " in marker:
                            start = marker.split("line ")[1].split(" ")[0]
                        else:
                            break
                        body_lines[j] = f"    [LACUNA \u2014 lines {start}\u2013{num} missing]"
                        break
            prev_had_content = False
            continue

        prev_had_content = True

        if status == "complete":
            indicator = "\u2588 "   # solid block — directly attested
        elif status == "partial":
            indicator = "\u2593 "   # medium shade — partially attested
        elif status == "reconstructed":
            indicator = "\u2591 "   # light shade — fully reconstructed
        elif status == "fragmentary":
            indicator = "\u2592 "   # dark shade — mostly reconstructed
        else:
            indicator = "  "

        body_lines.append(f"{indicator}{num:>4}. {translit}")
        if trans:
            body_lines.append(f"        {trans}")

    return header + "\n".join(body_lines)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Assembling the Epic of Gilgamesh from eBL data...")
    print()
    print(f"  {'Tablet':>8} | {'Lines':>5} | {'Attested':>10} | {'Partial':>9} | {'Recon':>9} | {'Missing':>9}")
    print(f"  {'':->8}-+-{'':->5}-+-{'':->10}-+-{'':->9}-+-{'':->9}-+-{'':->9}")

    all_tablets = []
    all_stats = []

    for tablet_name in SB_TABLETS:
        tablet = process_tablet(tablet_name)
        stats = compute_stats(tablet)
        all_tablets.append(tablet)
        all_stats.append(stats)

        print(f"  {tablet_name:>8} | {stats['total']:>5} | "
              f"{stats['attested']:>4} ({stats['pct_attested']:>4.0f}%) | "
              f"{stats['partially']:>4}      | "
              f"{stats['reconstructed_only']:>4}      | "
              f"{stats['missing']:>4}     ")

    # Overall stats
    total_lines = sum(s["total"] for s in all_stats)
    total_attested = sum(s["attested"] for s in all_stats)
    total_partially = sum(s["partially"] for s in all_stats)
    total_recon = sum(s["reconstructed_only"] for s in all_stats)
    total_missing = sum(s["missing"] for s in all_stats)
    pct_attested = (total_attested / total_lines * 100) if total_lines > 0 else 0
    pct_coverage = ((total_lines - total_missing) / total_lines * 100) if total_lines > 0 else 0

    print(f"  {'':->8}-+-{'':->5}-+-{'':->10}-+-{'':->9}-+-{'':->9}-+-{'':->9}")
    print(f"  {'TOTAL':>8} | {total_lines:>5} | "
          f"{total_attested:>4} ({pct_attested:>4.0f}%) | "
          f"{total_partially:>4}      | "
          f"{total_recon:>4}      | "
          f"{total_missing:>4}     ")
    print()
    print(f"  Directly attested (readable on clay):  {total_attested}/{total_lines} ({pct_attested:.1f}%)")
    print(f"  Total coverage (incl. reconstruction):  {total_lines - total_missing}/{total_lines} ({pct_coverage:.1f}%)")
    print(f"  Full lacunae (no text at all):          {total_missing}/{total_lines} ({total_missing/total_lines*100:.1f}%)")

    # Build the document
    doc_parts = []

    doc_parts.append(f"""{'#' * 72}
#{'THE EPIC OF GILGAMESH':^70}#
#{'Standard Babylonian Version':^70}#
#{'':^70}#
#{'Assembled from the Electronic Babylonian Literature (eBL)':^70}#
#{'Fragmentarium \u2014 ebl.lmu.de':^70}#
{'#' * 72}

COMPLETENESS (two-tier):
  Directly attested (readable on clay):  {total_attested}/{total_lines} lines ({pct_attested:.0f}%)
  Total coverage (incl. reconstruction): {total_lines - total_missing}/{total_lines} lines ({pct_coverage:.0f}%)
  Full lacunae (no text at all):         {total_missing}/{total_lines} lines

The difference between {pct_attested:.0f}% and {pct_coverage:.0f}% is the {total_partially + total_recon} lines
where scholars have reconstructed text [in square brackets] based on
parallel passages, repetitive patterns, and contextual inference.
These restorations range from near-certain to speculative.

LEGEND:
  \u2588  Directly attested \u2014 readable on the clay tablet
  \u2593  Partially attested \u2014 some text direct, some [reconstructed]
  \u2592  Mostly reconstructed \u2014 predominantly [brackets]
  \u2591  Fully reconstructed \u2014 entirely [scholarly restoration]
  [LACUNA] \u2014 text missing, no reconstruction available

Source: Electronic Babylonian Literature (eBL) Fragmentarium
        Ludwig-Maximilians-Universit\u00e4t M\u00fcnchen
        https://www.ebl.lmu.de/corpus/L/1/4
""")

    # Each tablet
    for tablet, stats in zip(all_tablets, all_stats):
        doc_parts.append(format_tablet(tablet, stats))

    # Summary table — two-tier
    doc_parts.append(f"""

{'=' * 72}
  COMPLETENESS SUMMARY
{'=' * 72}

  Tablet  | Lines | Attested |  Partial | Reconstr | Missing | Clay %% | Total %%
  --------|-------|----------|----------|----------|---------|---------|--------""")

    for tablet, stats in zip(all_tablets, all_stats):
        doc_parts.append(
            f"  {tablet['name']:>7} | {stats['total']:>5} | "
            f"{stats['attested']:>8} | "
            f"{stats['partially']:>8} | "
            f"{stats['reconstructed_only']:>8} | "
            f"{stats['missing']:>7} | "
            f"{stats['pct_attested']:>5.0f}%  | "
            f"{stats['pct_reconstructed']:>5.0f}%"
        )

    doc_parts.append(f"  --------|-------|----------|----------|----------|---------|---------|--------")
    doc_parts.append(
        f"  {'TOTAL':>7} | {total_lines:>5} | "
        f"{total_attested:>8} | "
        f"{total_partially:>8} | "
        f"{total_recon:>8} | "
        f"{total_missing:>7} | "
        f"{pct_attested:>5.0f}%  | "
        f"{pct_coverage:>5.0f}%"
    )

    doc_parts.append(f"""
  "Clay %%"  = lines directly readable on extant tablet fragments
  "Total %%" = all lines including scholarly [reconstructions]

  The gap between these two numbers ({pct_coverage:.0f}% - {pct_attested:.0f}% = {pct_coverage - pct_attested:.0f}%) represents
  {total_partially + total_recon} lines of scholarly restoration that new fragment
  discoveries could either confirm or correct.
""")

    # Write output
    output_path = OUTPUT_DIR / "epic_of_gilgamesh.txt"
    output_path.write_text("\n".join(doc_parts))
    print(f"\nOutput written to {output_path}")


if __name__ == "__main__":
    main()
