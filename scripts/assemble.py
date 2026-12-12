"""
Assemble the Epic of Gilgamesh from fetched eBL API data.

Parses raw JSON display data for all Standard Babylonian tablets (I-XII),
extracts reconstructed transliterations and English translations,
identifies gaps, and produces a readable composite text.

Bracket counts describe editorial markup in the first reconstruction variant.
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
        return json.loads(filepath.read_text(encoding="utf-8"))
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
      complete      — no bracketed letters
      partial       — some but at most half of letters in brackets
      fragmentary   — more than half, but not all, of letters in brackets
      reconstructed — entirely in brackets
      missing       — no alphabetic characters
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
    """Count lines by bracket density, preserving the original grouped fields."""
    lines = tablet["lines"]
    total = len(lines)
    counts = {"complete": 0, "partial": 0, "reconstructed": 0, "fragmentary": 0, "missing": 0}
    for line in lines:
        status = line.get("status", "missing")
        counts[status] = counts.get(status, 0) + 1

    # Legacy key "attested" counts lines without bracketed letters
    attested = counts["complete"]
    # The old grouped total combines partial and fragmentary lines
    partially = counts["partial"] + counts["fragmentary"]
    # Fully reconstructed = entirely in brackets
    reconstructed = counts["reconstructed"]
    # Missing = no alphabetic characters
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
    header = f"""
{'=' * 72}
  TABLET {name} — "{title}"
  Lines: {stats['total']}
  █ Complete        {stats['complete']:>4}
  ▓ Partial         {stats['partial']:>4}
  ▒ Fragmentary     {stats['fragmentary']:>4}
  ░ Reconstructed   {stats['reconstructed']:>4}
    Missing         {stats['missing']:>4}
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
            indicator = "\u2588 "   # solid block — no bracketed letters
        elif status == "partial":
            indicator = "\u2593 "   # medium shade — some bracketed letters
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


def render_epic() -> str:
    """Build the text and summary from one set of per-tablet counts."""
    tablets = [process_tablet(name) for name in SB_TABLETS]
    summaries = [compute_stats(tablet) for tablet in tablets]
    columns = ("total", "complete", "partial", "fragmentary", "reconstructed", "missing")
    totals = {key: sum(s[key] for s in summaries) for key in columns}
    if any(not s["total"] for s in summaries):
        raise ValueError("All twelve Standard Babylonian tablets must contain lines")
    n = totals["total"]
    covered = n - totals["missing"]
    header = f"""THE EPIC OF GILGAMESH
Standard Babylonian version
Electronic Babylonian Literature (eBL) Fragmentarium
https://www.ebl.lmu.de/corpus/L/1/4

In the first reconstruction variant, {covered:,} of {n:,} lines ({covered/n:.1%})
contain alphabetic text. Of these, {totals['complete']:,} have no bracketed letters
and {covered - totals['complete']:,} contain at least one bracketed letter.

The symbols describe the share of letters within square brackets.
The markup cannot measure the physical condition of the tablets.

  █  Complete         No bracketed letters
  ▓  Partial          Up to half the letters in brackets
  ▒  Fragmentary      More than half but less than all in brackets
  ░  Reconstructed    Every letter in brackets
  [LACUNA]            No alphabetic text in this variant
"""

    def summary_row(name, counts):
        return f"{name:>7}" + "".join(f" | {counts[key]:>8}" for key in columns)

    rows = [header]
    rows.extend(format_tablet(t, s) for t, s in zip(tablets, summaries))
    rows.extend(["", "LINE COUNTS BY BRACKET DENSITY", "",
                 " Tablet |    Lines | Complete |  Partial |    Frag. |   Recon. |  Missing"])
    rows.extend(summary_row(t["name"], s) for t, s in zip(tablets, summaries))
    rows.append(summary_row("TOTAL", totals))
    return "\n".join(rows) + "\n"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "epic_of_gilgamesh.txt"
    text = render_epic()
    # Keep the original top-level reading copy in sync with the pipeline output.
    output_path.write_text(text, encoding="utf-8")
    (OUTPUT_DIR.parent / output_path.name).write_text(text, encoding="utf-8")
    print(text.split("LINE COUNTS BY BRACKET DENSITY")[-1])
    print(f"Output written to {output_path}")


if __name__ == "__main__":
    main()
