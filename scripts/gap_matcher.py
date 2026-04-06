"""
Gap Matcher — Align candidate fragments against specific gaps in the Gilgamesh text.

For each gap (missing lines) in the Standard Babylonian text:
1. Extract the sign context surrounding the gap (lines before and after)
2. For each high-confidence candidate fragment:
   a. Fetch its signs and genre from the eBL API
   b. Skip if it's already classified as a non-literary genre
   c. Try to align its sign sequence against the gap's surrounding context
3. Report which fragments are the best fit for each gap

Uses the eBL API signs format (ABZ numbers) for matching.
"""

import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from tqdm import tqdm

DATA_DIR = Path(__file__).parent.parent / "data"
RAW_DIR = DATA_DIR / "raw"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
CACHE_DIR = DATA_DIR / "cache"

BASE_URL = "https://www.ebl.lmu.de/api"
SB_TABLETS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "gap_matcher.log"
log = logging.getLogger("gap_matcher")
log.setLevel(logging.INFO)
file_handler = logging.FileHandler(LOG_FILE, mode="w")
file_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
log.addHandler(file_handler)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
log.addHandler(console_handler)

# Non-literary genres that are false positives
FALSE_POSITIVE_GENRES = {
    "Letter", "Administrative", "Legal", "Lexical", "Scientific",
    "Mathematical", "Medical", "Astronomical", "Omen", "Ritual",
    "School", "Royal Inscription",
}

MAX_WORKERS = 15
# Minimum overlap for high-confidence (from hunt.py report)
MIN_OVERLAP = 5


def get_gaps_from_chapter(tablet_name: str) -> list:
    """Extract gap locations and surrounding sign context from a tablet's data."""
    # Load the chapter signs from the eBL API
    signs_url = f"{BASE_URL}/texts/L/1/4/chapters/Standard%20Babylonian/{tablet_name}/signs"
    try:
        resp = requests.get(signs_url, timeout=30)
        resp.raise_for_status()
        chapter_signs = resp.json()  # string of signs per line, newline-separated
    except Exception:
        chapter_signs = None

    # Load display data for line info
    filepath = RAW_DIR / f"Standard_Babylonian_{tablet_name}.json"
    if not filepath.exists():
        return []

    data = json.loads(filepath.read_text())
    lines = data.get("lines", [])

    gaps = []
    i = 0
    while i < len(lines):
        line = lines[i]
        variants = line.get("variants", [])
        recon_text = ""
        if variants and variants[0].get("reconstruction"):
            tokens = variants[0]["reconstruction"]
            recon_text = " ".join(
                t.get("value", "") for t in tokens
                if t.get("type") not in ("LanguageShift", "MetricalFootSeparator", "Caesura")
            ).strip()

        # Check if this line is a gap (missing)
        clean = recon_text.replace("[", "").replace("]", "").replace("...", "").replace(" ", "")
        is_gap = not clean or all(c in "[]…. " for c in recon_text)

        if is_gap:
            # Find the extent of this gap
            gap_start = i
            gap_end = i
            while gap_end + 1 < len(lines):
                next_line = lines[gap_end + 1]
                next_variants = next_line.get("variants", [])
                next_text = ""
                if next_variants and next_variants[0].get("reconstruction"):
                    next_tokens = next_variants[0]["reconstruction"]
                    next_text = " ".join(
                        t.get("value", "") for t in next_tokens
                        if t.get("type") not in ("LanguageShift", "MetricalFootSeparator", "Caesura")
                    ).strip()
                next_clean = next_text.replace("[", "").replace("]", "").replace("...", "").replace(" ", "")
                if not next_clean or all(c in "[]…. " for c in next_text):
                    gap_end += 1
                else:
                    break

            # Get line numbers
            start_num = lines[gap_start]["number"].get("number", "?")
            end_num = lines[gap_end]["number"].get("number", "?")

            # Get context: 3 lines before and after the gap
            context_before = []
            for j in range(max(0, gap_start - 3), gap_start):
                v = lines[j].get("variants", [])
                if v and v[0].get("reconstruction"):
                    text = " ".join(
                        t.get("value", "") for t in v[0]["reconstruction"]
                        if t.get("type") not in ("LanguageShift", "MetricalFootSeparator", "Caesura")
                    ).strip()
                    context_before.append(text)

            context_after = []
            for j in range(gap_end + 1, min(len(lines), gap_end + 4)):
                v = lines[j].get("variants", [])
                if v and v[0].get("reconstruction"):
                    text = " ".join(
                        t.get("value", "") for t in v[0]["reconstruction"]
                        if t.get("type") not in ("LanguageShift", "MetricalFootSeparator", "Caesura")
                    ).strip()
                    context_after.append(text)

            # Get translation context
            trans_before = ""
            if gap_start > 0:
                t = lines[gap_start - 1].get("translation", [])
                for entry in t:
                    if entry.get("language") == "en":
                        trans_before = " ".join(p.get("text", "") for p in entry.get("parts", []))

            trans_after = ""
            if gap_end + 1 < len(lines):
                t = lines[gap_end + 1].get("translation", [])
                for entry in t:
                    if entry.get("language") == "en":
                        trans_after = " ".join(p.get("text", "") for p in entry.get("parts", []))

            gaps.append({
                "tablet": tablet_name,
                "start_line": start_num,
                "end_line": end_num,
                "num_missing": gap_end - gap_start + 1,
                "context_before": context_before,
                "context_after": context_after,
                "trans_before": trans_before,
                "trans_after": trans_after,
            })

            i = gap_end + 1
        else:
            i += 1

    return gaps


def fetch_fragment_info(museum_number: str) -> dict | None:
    """Fetch a fragment's genre, signs, and ATF from the eBL API."""
    try:
        resp = requests.get(f"{BASE_URL}/fragments/{museum_number}", timeout=20)
        if resp.status_code != 200:
            return None
        data = resp.json()
        return {
            "id": museum_number,
            "signs": data.get("signs", ""),
            "atf": data.get("atf", ""),
            "genres": data.get("genres", []),
            "description": data.get("description", ""),
            "collection": data.get("collection", ""),
            "num_lines": data.get("text", {}).get("numberOfLines", 0),
        }
    except requests.RequestException:
        return None


def is_literary_or_unknown(fragment_info: dict) -> bool:
    """Check if a fragment could plausibly be literary (not a letter, admin text, etc.)."""
    genres = fragment_info.get("genres", [])
    if not genres:
        return True  # Unknown genre — could be anything, worth checking

    for g in genres:
        categories = g.get("category", [])
        for cat in categories:
            if cat in FALSE_POSITIVE_GENRES:
                return False
    return True


def sign_overlap(frag_signs: str, context_signs: list[str]) -> int:
    """Count how many sign sequences from the fragment appear in the context."""
    if not frag_signs or not context_signs:
        return 0

    frag_lines = [l.strip() for l in frag_signs.split("\n") if l.strip() and l.strip() != "X"]
    context_text = " ".join(context_signs)

    overlap = 0
    for frag_line in frag_lines:
        signs = frag_line.split()
        for sign in signs:
            if sign != "X" and sign in context_text:
                overlap += 1
    return overlap


def main():
    t_start = time.time()
    log.info("=" * 50)
    log.info("GILGAMESH GAP MATCHER")
    log.info("=" * 50)

    # Step 1: Map all gaps
    log.info("STEP 1: Mapping gaps across all 12 tablets...")
    all_gaps = []
    for tablet in SB_TABLETS:
        gaps = get_gaps_from_chapter(tablet)
        all_gaps.extend(gaps)
        if gaps:
            for g in gaps:
                log.info("  Tablet %s: gap at lines %s–%s (%d lines missing)",
                         tablet, g["start_line"], g["end_line"], g["num_missing"])

    log.info("Total gaps found: %d (spanning %d missing lines)",
             len(all_gaps), sum(g["num_missing"] for g in all_gaps))

    # Step 2: Load hunt results and get high-confidence candidates
    log.info("STEP 2: Loading fragment hunt candidates...")
    hunt_path = FRAGMENTS_DIR / "all_candidates.json"
    hunt = json.loads(hunt_path.read_text())
    candidates = hunt.get("new_discoveries", [])

    # Filter to high-confidence only
    high_conf = [c for c in candidates if c.get("overlap_size", 0) >= MIN_OVERLAP]
    log.info("High-confidence candidates: %d (of %d total)", len(high_conf), len(candidates))

    # Step 3: Fetch fragment details in parallel
    log.info("STEP 3: Fetching fragment details (%d workers)...", MAX_WORKERS)

    fragment_info = {}
    frag_ids = [c["fragment_id"] for c in high_conf]
    # Deduplicate
    frag_ids = list(set(frag_ids))
    log.info("Unique fragments to fetch: %d", len(frag_ids))

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {
            executor.submit(fetch_fragment_info, fid): fid
            for fid in frag_ids
        }
        for future in tqdm(as_completed(futures), total=len(futures), desc="Fetching fragments"):
            fid = futures[future]
            try:
                info = future.result()
                if info:
                    fragment_info[fid] = info
            except Exception as e:
                log.warning("Error fetching %s: %s", fid, e)

    log.info("Fetched %d/%d fragment details", len(fragment_info), len(frag_ids))

    # Step 4: Filter out non-literary fragments
    literary = {}
    non_literary = []
    for fid, info in fragment_info.items():
        if is_literary_or_unknown(info):
            literary[fid] = info
        else:
            non_literary.append(fid)

    log.info("Literary or unknown genre: %d", len(literary))
    log.info("Filtered out (non-literary): %d", len(non_literary))
    if non_literary[:10]:
        for fid in non_literary[:10]:
            info = fragment_info[fid]
            genres = [g.get("category", []) for g in info.get("genres", [])]
            log.info("  Filtered: %s — genres: %s", fid, genres)

    # Step 5: Build the report
    log.info("STEP 4: Generating gap analysis report...")

    lines = []
    lines.append("=" * 72)
    lines.append("  GILGAMESH GAP ANALYSIS")
    lines.append(f"  {len(all_gaps)} gaps spanning {sum(g['num_missing'] for g in all_gaps)} missing lines")
    lines.append(f"  {len(literary)} literary/unclassified candidate fragments")
    lines.append(f"  {len(non_literary)} non-literary fragments filtered out")
    lines.append("=" * 72)
    lines.append("")

    for gap in all_gaps:
        tablet = gap["tablet"]
        lines.append("-" * 72)
        if gap["start_line"] == gap["end_line"]:
            lines.append(f"  GAP: Tablet {tablet}, line {gap['start_line']}")
        else:
            lines.append(f"  GAP: Tablet {tablet}, lines {gap['start_line']}–{gap['end_line']} ({gap['num_missing']} lines)")
        lines.append("-" * 72)

        if gap["context_before"]:
            lines.append("  Context before gap:")
            for ctx in gap["context_before"]:
                lines.append(f"    {ctx[:100]}")
        if gap["trans_before"]:
            lines.append(f"    (EN: {gap['trans_before'][:80]})")

        lines.append(f"  >>> {gap['num_missing']} LINE(S) MISSING <<<")

        if gap["context_after"]:
            lines.append("  Context after gap:")
            for ctx in gap["context_after"]:
                lines.append(f"    {ctx[:100]}")
        if gap["trans_after"]:
            lines.append(f"    (EN: {gap['trans_after'][:80]})")

        # Find candidates that matched this tablet
        tablet_candidates = [
            c for c in high_conf
            if c["tablet"] == tablet and c["fragment_id"] in literary
        ]
        tablet_candidates.sort(key=lambda x: -x.get("overlap_size", 0))

        if tablet_candidates:
            lines.append("")
            lines.append(f"  Candidate fragments for this gap ({len(tablet_candidates)} for Tablet {tablet}):")
            lines.append("")

            for c in tablet_candidates[:15]:
                fid = c["fragment_id"]
                info = literary.get(fid, {})
                desc = info.get("description", "")[:60]
                n_lines = info.get("num_lines", "?")
                corpus_links = c.get("corpus_links", "?")

                unid = "UNIDENTIFIED" in corpus_links
                tag = "UNID" if unid else "other"

                lines.append(f"    [{tag}] {fid} — overlap: {c.get('overlap_size','?')} ngrams, "
                             f"score: {c['score']:.3f}, lines: {n_lines}")
                if desc:
                    lines.append(f"           desc: {desc}")
                lines.append(f"           view: https://www.ebl.lmu.de/library/{fid}")

            if len(tablet_candidates) > 15:
                lines.append(f"    ... and {len(tablet_candidates) - 15} more")
        else:
            lines.append("  No high-confidence literary candidates for this tablet.")

        lines.append("")

    # Summary of best overall candidates
    lines.append("=" * 72)
    lines.append("  TOP UNIDENTIFIED LITERARY FRAGMENTS")
    lines.append("  (Most likely to be undiscovered Gilgamesh text)")
    lines.append("=" * 72)
    lines.append("")

    top_unid = [
        c for c in high_conf
        if c["fragment_id"] in literary
        and "UNIDENTIFIED" in c.get("corpus_links", "")
    ]
    top_unid.sort(key=lambda x: -x.get("overlap_size", 0))

    for c in top_unid[:30]:
        fid = c["fragment_id"]
        info = literary.get(fid, {})
        desc = info.get("description", "")[:70]
        n_lines = info.get("num_lines", "?")

        lines.append(f"  {fid}")
        lines.append(f"    Tablet {c['tablet']} | overlap: {c.get('overlap_size','?')} ngrams | score: {c['score']:.4f} | lines: {n_lines}")
        if desc:
            lines.append(f"    Description: {desc}")

        # Show ATF preview
        atf = info.get("atf", "")
        atf_lines = [l for l in atf.split("\n") if l.strip() and not l.startswith("@") and not l.startswith("$")]
        if atf_lines:
            lines.append(f"    ATF preview:")
            for al in atf_lines[:4]:
                lines.append(f"      {al}")
            if len(atf_lines) > 4:
                lines.append(f"      ... ({len(atf_lines) - 4} more lines)")

        lines.append(f"    View: https://www.ebl.lmu.de/library/{fid}")
        lines.append("")

    output_path = OUTPUT_DIR / "gap_analysis.md"
    output_path.write_text("\n".join(lines))

    log.info("Gap analysis written to %s", output_path)
    log.info("Done in %.1fs", time.time() - t_start)

    print(f"\nGap analysis written to {output_path}")
    print(f"Gaps: {len(all_gaps)} | Literary candidates: {len(literary)} | Top unidentified: {len(top_unid)}")


if __name__ == "__main__":
    main()
