"""
Generate the final combined report for the Gilgamesh project.

Combines:
1. The assembled epic text with completeness stats
2. Fragment hunt results, ranked by quality (overlap size, not just score)
3. Gap analysis showing exactly what's still missing
"""

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
FRAGMENTS_DIR = DATA_DIR / "fragments"


def load_hunt_results() -> dict:
    """Load the fragment hunt results."""
    path = FRAGMENTS_DIR / "all_candidates.json"
    if path.exists():
        return json.loads(path.read_text())
    return {"new_discoveries": [], "already_known": [], "metadata": {}}


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    hunt = load_hunt_results()

    new = hunt.get("new_discoveries", [])
    known = hunt.get("already_known", [])
    meta = hunt.get("metadata", {})

    # Separate candidates by quality
    # High confidence: overlap >= 5 n-grams (multiple sign sequences match)
    # Medium confidence: overlap 3-4 n-grams
    # Low confidence: overlap 1-2 n-grams (could be coincidence on tiny fragments)
    high_conf = [c for c in new if c.get("overlap_size", 0) >= 5]
    med_conf = [c for c in new if 3 <= c.get("overlap_size", 0) < 5]
    low_conf = [c for c in new if c.get("overlap_size", 0) < 3]

    # Sort each tier by overlap size descending, then score
    high_conf.sort(key=lambda x: (-x.get("overlap_size", 0), -x["score"]))
    med_conf.sort(key=lambda x: (-x.get("overlap_size", 0), -x["score"]))
    low_conf.sort(key=lambda x: (-x.get("overlap_size", 0), -x["score"]))

    # Count candidates per tablet
    tablet_counts = {}
    for c in new:
        t = c["tablet"]
        tablet_counts[t] = tablet_counts.get(t, 0) + 1

    lines = []

    # Header
    lines.append("=" * 72)
    lines.append("")
    lines.append("  THE EPIC OF GILGAMESH — RECONSTRUCTION REPORT")
    lines.append("")
    lines.append("  Source: Electronic Babylonian Literature (eBL) Fragmentarium")
    lines.append("  https://www.ebl.lmu.de/corpus/L/1/4")
    lines.append("")
    lines.append(f"  Fragments in database: {meta.get('fragments_searched', '?')}")
    lines.append(f"  Score threshold: {meta.get('score_threshold', '?')}")
    lines.append(f"  Hunt runtime: {meta.get('runtime_seconds', '?')}s")
    lines.append("")
    lines.append("=" * 72)

    # Summary
    lines.append("")
    lines.append("SUMMARY")
    lines.append("-" * 40)
    lines.append("")
    lines.append("The full assembled text is in: epic_of_gilgamesh.txt")
    lines.append("")
    lines.append("Fragment hunt results:")
    lines.append(f"  Total candidates found:     {len(new)}")
    lines.append(f"  High confidence (5+ ngrams): {len(high_conf)}")
    lines.append(f"  Medium confidence (3-4):     {len(med_conf)}")
    lines.append(f"  Low confidence (1-2):        {len(low_conf)}")
    lines.append(f"  Already known Gilgamesh:     {len(known)}")
    lines.append("")
    lines.append("Candidates per tablet:")
    for t in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]:
        count = tablet_counts.get(t, 0)
        bar = "#" * min(count // 5, 40)
        lines.append(f"  Tablet {t:>4}: {count:>4} candidates  {bar}")

    # High-confidence candidates
    if high_conf:
        lines.append("")
        lines.append("=" * 72)
        lines.append("  HIGH-CONFIDENCE CANDIDATES (5+ overlapping n-gram sequences)")
        lines.append("  These fragments share multiple sign sequences with Gilgamesh")
        lines.append("  and are NOT currently catalogued as part of the epic.")
        lines.append("=" * 72)
        lines.append("")

        for c in high_conf:
            unid = "UNIDENTIFIED" in c.get("corpus_links", "")
            tag = " *** UNIDENTIFIED ***" if unid else ""
            lines.append(f"  {c['fragment_id']}{tag}")
            lines.append(f"    Match: SB Tablet {c['tablet']} | Score: {c['score']:.4f} | Overlap: {c.get('overlap_size', '?')} n-grams")
            lines.append(f"    Catalogued as: {c.get('corpus_links', '?')}")
            lines.append(f"    View: https://www.ebl.lmu.de/library/{c['fragment_id']}")
            lines.append("")

    # Medium-confidence candidates
    if med_conf:
        lines.append("")
        lines.append("-" * 72)
        lines.append("  MEDIUM-CONFIDENCE CANDIDATES (3-4 overlapping n-grams)")
        lines.append("-" * 72)
        lines.append("")

        for c in med_conf[:100]:  # Cap at 100
            unid = "UNIDENTIFIED" in c.get("corpus_links", "")
            tag = " [UNID]" if unid else ""
            lines.append(f"  {c['fragment_id']}{tag} — Tablet {c['tablet']} | score={c['score']:.4f} | overlap={c.get('overlap_size', '?')}")
            if not unid:
                lines.append(f"    Currently: {c.get('corpus_links', '?')}")

        if len(med_conf) > 100:
            lines.append(f"  ... and {len(med_conf) - 100} more")

    # Low-confidence note
    lines.append("")
    lines.append("-" * 72)
    lines.append(f"  LOW-CONFIDENCE CANDIDATES: {len(low_conf)} fragments with 1-2 n-gram overlap")
    lines.append("  (Likely noise — very small fragments where few signs happen to match)")
    lines.append("  Full list available in: data/fragments/all_candidates.json")
    lines.append("-" * 72)

    # Already-known Gilgamesh fragments
    lines.append("")
    lines.append("-" * 72)
    lines.append("  CONFIRMED GILGAMESH FRAGMENTS (already catalogued)")
    lines.append("-" * 72)
    lines.append("")
    for c in sorted(known, key=lambda x: -x["score"]):
        lines.append(f"  {c['fragment_id']}: Tablet {c['tablet']} (score: {c['score']:.4f})")

    # What to do next
    lines.append("")
    lines.append("=" * 72)
    lines.append("  NEXT STEPS")
    lines.append("=" * 72)
    lines.append("")
    lines.append("1. Review the HIGH-CONFIDENCE candidates above, especially any marked")
    lines.append("   UNIDENTIFIED — these are fragments with no known text attribution")
    lines.append("   that share significant sign sequences with Gilgamesh.")
    lines.append("")
    lines.append("2. Click the eBL links to view each fragment's transliteration and")
    lines.append("   compare it visually against the Gilgamesh text.")
    lines.append("")
    lines.append("3. For genuinely promising matches, contact the eBL team at LMU Munich")
    lines.append("   (Prof. Enrique Jimenez) — they can verify with the physical tablets.")
    lines.append("")
    lines.append("4. The assembled text (epic_of_gilgamesh.txt) shows exactly where the")
    lines.append("   138 missing lines are. Cross-reference candidate fragments against")
    lines.append("   those specific gaps to see if any could fill them.")
    lines.append("")

    report_path = OUTPUT_DIR / "report.md"
    report_path.write_text("\n".join(lines))
    print(f"Report written to {report_path}")
    print()
    print(f"Summary: {len(high_conf)} high-confidence, {len(med_conf)} medium, {len(low_conf)} low-confidence candidates")
    print(f"Full text: output/epic_of_gilgamesh.txt")
    print(f"Hunt details: output/fragment_candidates.md")
    print(f"Report: output/report.md")


if __name__ == "__main__":
    main()
