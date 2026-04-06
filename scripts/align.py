"""
Positional Sign Alignment — find WHERE candidate fragments fit in the Gilgamesh text.

For each candidate fragment:
1. Get its ABZ sign sequence from the eBL API
2. Get the full sign sequence for the matched Gilgamesh tablet
3. Slide the fragment's sign lines across the tablet's lines
4. Score each position by consecutive sign matches
5. Report the best-fit position with a confidence metric

This is essentially Smith-Waterman style alignment adapted for cuneiform tablets.
"""

import json
import logging
import pickle
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from tqdm import tqdm

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
CACHE_DIR = DATA_DIR / "cache"

BASE_URL = "https://www.ebl.lmu.de/api"
SB_TABLETS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "align.log"
log = logging.getLogger("align")
log.setLevel(logging.INFO)
for handler in [logging.FileHandler(LOG_FILE, mode="w"), logging.StreamHandler()]:
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
    log.addHandler(handler)

MAX_WORKERS = 15


def parse_signs_to_lines(signs_str: str) -> list[list[str]]:
    """Parse a signs string into a list of lines, each a list of ABZ tokens."""
    if not signs_str:
        return []
    result = []
    for line in signs_str.strip().split("\n"):
        tokens = [t for t in line.strip().split() if t]
        if tokens:
            result.append(tokens)
    return result


def fetch_chapter_signs(tablet: str) -> list[list[str]] | None:
    """Fetch the composite ABZ sign sequence for a Gilgamesh tablet.

    Merges all manuscript sign sequences into a composite where each line
    has the union of all attested signs across manuscripts.
    """
    cache_path = CACHE_DIR / f"chapter_abz_signs_SB_{tablet}.json"
    if cache_path.exists():
        return json.loads(cache_path.read_text())

    # Load the cached ChapterModel which has manuscript signs in ABZ format
    chapter_cache = CACHE_DIR / f"gilgamesh_SB_{tablet}.pkl"
    if not chapter_cache.exists():
        log.error("No cached chapter model for tablet %s", tablet)
        return None

    with open(chapter_cache, "rb") as f:
        chapter = pickle.load(f)

    # chapter.signs is a list of strings — one per manuscript
    # Each string has lines separated by \n, signs separated by spaces
    # We need to merge all manuscripts into a composite

    # First, split each manuscript into lines
    all_ms_lines = []
    for ms_signs in chapter.signs:
        if isinstance(ms_signs, str):
            ms_lines = [l.strip().split() for l in ms_signs.strip().split("\n") if l.strip()]
            all_ms_lines.append(ms_lines)

    if not all_ms_lines:
        return None

    # Find the maximum number of lines across manuscripts
    max_lines = max(len(ms) for ms in all_ms_lines)

    # Also load display data to get line numbers
    raw_path = DATA_DIR / "raw" / f"Standard_Babylonian_{tablet}.json"
    line_numbers = []
    if raw_path.exists():
        display = json.loads(raw_path.read_text())
        for line_data in display.get("lines", []):
            line_numbers.append(line_data.get("number", {}).get("number", "?"))

    # Build composite: for each line position, collect all unique non-X signs
    chapter_lines = []
    for i in range(max_lines):
        composite_signs = set()
        for ms_lines in all_ms_lines:
            if i < len(ms_lines):
                for sign in ms_lines[i]:
                    if sign != "X":
                        composite_signs.add(sign)

        line_num = line_numbers[i] if i < len(line_numbers) else i + 1
        chapter_lines.append({
            "number": line_num,
            "signs": sorted(composite_signs),
            "raw": " ".join(sorted(composite_signs)),
        })

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(chapter_lines, ensure_ascii=False, indent=2))
    return chapter_lines


def fetch_fragment_data(museum_number: str) -> dict | None:
    """Fetch a fragment's signs, ATF, and metadata."""
    try:
        resp = requests.get(f"{BASE_URL}/fragments/{museum_number}", timeout=20)
        if resp.status_code != 200:
            return None
        data = resp.json()
        return {
            "id": museum_number,
            "signs": data.get("signs", ""),
            "atf": data.get("atf", ""),
            "description": data.get("description", ""),
            "genres": data.get("genres", []),
            "num_lines": data.get("text", {}).get("numberOfLines", 0),
        }
    except requests.RequestException:
        return None


def align_fragment_to_chapter(frag_sign_lines: list[list[str]],
                               chapter_lines: list[dict],
                               ) -> list[dict]:
    """Slide fragment lines across chapter lines and score each position.

    Returns a list of alignment results sorted by score descending.
    """
    if not frag_sign_lines or not chapter_lines:
        return []

    frag_len = len(frag_sign_lines)
    chapter_len = len(chapter_lines)
    results = []

    # Slide the fragment across every possible position in the chapter
    for start_pos in range(chapter_len - frag_len + 1):
        total_matches = 0
        total_signs = 0
        line_scores = []

        for frag_idx in range(frag_len):
            ch_idx = start_pos + frag_idx
            frag_signs = set(s.lower() for s in frag_sign_lines[frag_idx] if s != "X")
            ch_signs = set(s.lower() for s in chapter_lines[ch_idx].get("signs", []))

            if not frag_signs:
                line_scores.append(0.0)
                continue

            matches = len(frag_signs & ch_signs)
            total_matches += matches
            total_signs += len(frag_signs)
            line_scores.append(matches / len(frag_signs) if frag_signs else 0.0)

        if total_signs == 0:
            continue

        score = total_matches / total_signs
        avg_line_score = sum(line_scores) / len(line_scores) if line_scores else 0

        # Bonus: count how many consecutive lines have >50% match
        consecutive = 0
        max_consecutive = 0
        for ls in line_scores:
            if ls > 0.3:
                consecutive += 1
                max_consecutive = max(max_consecutive, consecutive)
            else:
                consecutive = 0

        results.append({
            "start_line": chapter_lines[start_pos]["number"],
            "end_line": chapter_lines[min(start_pos + frag_len - 1, chapter_len - 1)]["number"],
            "start_idx": start_pos,
            "score": score,
            "avg_line_score": avg_line_score,
            "total_matches": total_matches,
            "total_signs": total_signs,
            "max_consecutive": max_consecutive,
            "line_scores": line_scores,
        })

    results.sort(key=lambda r: (-r["max_consecutive"], -r["score"]))
    return results


def classify_confidence(best: dict, frag_lines: int) -> tuple[str, float]:
    """Classify alignment confidence based on match quality."""
    score = best["score"]
    consec = best["max_consecutive"]
    matches = best["total_matches"]

    # Confidence heuristic:
    # - High: >40% sign match AND >3 consecutive matching lines AND >10 total matches
    # - Medium: >25% sign match AND >2 consecutive matching lines
    # - Low: anything above threshold
    # - None: poor match

    if score >= 0.4 and consec >= 3 and matches >= 10:
        confidence = min(0.95, 0.5 + score * 0.3 + consec * 0.05)
        return "HIGH", confidence
    elif score >= 0.25 and consec >= 2:
        confidence = min(0.7, 0.3 + score * 0.3 + consec * 0.05)
        return "MEDIUM", confidence
    elif score >= 0.15:
        confidence = min(0.4, 0.1 + score * 0.3)
        return "LOW", confidence
    else:
        return "NONE", 0.0


def main():
    t_start = time.time()
    log.info("=" * 50)
    log.info("POSITIONAL SIGN ALIGNMENT")
    log.info("=" * 50)

    # Load candidate fragments from hunt results
    hunt_path = FRAGMENTS_DIR / "all_candidates.json"
    hunt = json.loads(hunt_path.read_text())
    candidates = hunt.get("new_discoveries", [])

    # Focus on high-overlap candidates (5+ n-grams from hunt)
    high_conf = [c for c in candidates if c.get("overlap_size", 0) >= 5]
    # Filter to those that were literary/unclassified in gap_matcher
    # For now, take top 100 by overlap size to keep runtime reasonable
    high_conf.sort(key=lambda x: -x.get("overlap_size", 0))
    top_candidates = high_conf[:100]

    log.info("Selected top %d candidates (by n-gram overlap) for alignment", len(top_candidates))

    # Step 1: Fetch chapter signs for all tablets
    log.info("STEP 1: Loading chapter sign sequences...")
    chapter_signs = {}
    for tablet in SB_TABLETS:
        signs = fetch_chapter_signs(tablet)
        if signs:
            chapter_signs[tablet] = signs
            log.info("  Tablet %s: %d lines of signs", tablet, len(signs))

    # Step 2: Fetch fragment data in parallel
    log.info("STEP 2: Fetching fragment data (%d workers)...", MAX_WORKERS)
    frag_ids = list(set(c["fragment_id"] for c in top_candidates))

    fragment_data = {}
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(fetch_fragment_data, fid): fid for fid in frag_ids}
        for future in tqdm(as_completed(futures), total=len(futures), desc="Fetching fragments"):
            fid = futures[future]
            try:
                info = future.result()
                if info:
                    fragment_data[fid] = info
            except Exception as e:
                log.warning("Error fetching %s: %s", fid, e)

    log.info("Fetched %d/%d fragments", len(fragment_data), len(frag_ids))

    # Step 3: Align each fragment against its matched tablet
    log.info("STEP 3: Running positional alignment...")

    alignments = []
    for candidate in tqdm(top_candidates, desc="Aligning"):
        fid = candidate["fragment_id"]
        tablet = candidate["tablet"]

        if fid not in fragment_data:
            continue
        if tablet not in chapter_signs:
            continue

        frag = fragment_data[fid]

        # Skip non-literary
        genres = frag.get("genres", [])
        genre_cats = []
        for g in genres:
            genre_cats.extend(g.get("category", []))
        if any(cat in ("Letter", "Administrative", "Legal") for cat in genre_cats):
            continue

        frag_sign_lines = parse_signs_to_lines(frag["signs"])
        if not frag_sign_lines:
            continue

        results = align_fragment_to_chapter(frag_sign_lines, chapter_signs[tablet])
        if not results:
            continue

        best = results[0]
        level, confidence = classify_confidence(best, len(frag_sign_lines))

        alignments.append({
            "fragment_id": fid,
            "tablet": tablet,
            "hunt_overlap": candidate.get("overlap_size", 0),
            "hunt_score": candidate["score"],
            "best_position": f"lines {best['start_line']}–{best['end_line']}",
            "align_score": best["score"],
            "sign_matches": best["total_matches"],
            "total_signs": best["total_signs"],
            "consecutive_lines": best["max_consecutive"],
            "confidence_level": level,
            "confidence_pct": confidence,
            "description": frag.get("description", "")[:80],
            "atf_preview": frag.get("atf", "")[:200],
            "num_frag_lines": len(frag_sign_lines),
            "top_3_positions": [
                {"lines": f"{r['start_line']}–{r['end_line']}",
                 "score": r["score"],
                 "matches": r["total_matches"],
                 "consecutive": r["max_consecutive"]}
                for r in results[:3]
            ],
        })

        if level in ("HIGH", "MEDIUM"):
            log.info("  %s [%s %.0f%%] → Tablet %s %s (score=%.3f, %d/%d signs, %d consec lines)",
                     fid, level, confidence * 100, tablet, best["start_line"],
                     best["score"], best["total_matches"], best["total_signs"],
                     best["max_consecutive"])

    # Sort by confidence
    alignments.sort(key=lambda a: (-a["confidence_pct"], -a["sign_matches"]))

    high = [a for a in alignments if a["confidence_level"] == "HIGH"]
    medium = [a for a in alignments if a["confidence_level"] == "MEDIUM"]
    low = [a for a in alignments if a["confidence_level"] == "LOW"]

    log.info("Alignment complete: %d HIGH, %d MEDIUM, %d LOW confidence",
             len(high), len(medium), len(low))

    # Step 4: Write report
    log.info("STEP 4: Writing alignment report...")

    lines = []
    lines.append("=" * 72)
    lines.append("  POSITIONAL SIGN ALIGNMENT — RESULTS")
    lines.append(f"  Fragments analyzed: {len(alignments)}")
    lines.append(f"  HIGH confidence: {len(high)}")
    lines.append(f"  MEDIUM confidence: {len(medium)}")
    lines.append(f"  LOW confidence: {len(low)}")
    lines.append(f"  Runtime: {time.time() - t_start:.0f}s")
    lines.append("=" * 72)
    lines.append("")
    lines.append("Method: Each fragment's ABZ sign sequence is slid across the")
    lines.append("full sign sequence of its matched Gilgamesh tablet. The best-fit")
    lines.append("position is scored by: % of fragment signs matching chapter signs,")
    lines.append("number of consecutive matching lines, and total sign matches.")
    lines.append("")

    if high:
        lines.append("=" * 72)
        lines.append("  HIGH CONFIDENCE ALIGNMENTS")
        lines.append("  Strong positional match — likely belongs to this section")
        lines.append("=" * 72)
        lines.append("")

        for a in high:
            lines.append(f"  {a['fragment_id']}  [{a['confidence_pct']:.0%} confidence]")
            lines.append(f"    Best fit: Tablet {a['tablet']}, {a['best_position']}")
            lines.append(f"    Sign match: {a['sign_matches']}/{a['total_signs']} ({a['align_score']:.0%})")
            lines.append(f"    Consecutive matching lines: {a['consecutive_lines']}/{a['num_frag_lines']}")
            lines.append(f"    Hunt n-gram overlap: {a['hunt_overlap']}")
            if a["description"]:
                lines.append(f"    Description: {a['description']}")
            lines.append(f"    View: https://www.ebl.lmu.de/library/{a['fragment_id']}")
            lines.append(f"    Alternative positions:")
            for pos in a["top_3_positions"]:
                lines.append(f"      lines {pos['lines']}: score={pos['score']:.3f}, matches={pos['matches']}, consec={pos['consecutive']}")
            lines.append("")

    if medium:
        lines.append("-" * 72)
        lines.append("  MEDIUM CONFIDENCE ALIGNMENTS")
        lines.append("-" * 72)
        lines.append("")

        for a in medium:
            lines.append(f"  {a['fragment_id']}  [{a['confidence_pct']:.0%}]")
            lines.append(f"    Best fit: Tablet {a['tablet']}, {a['best_position']}")
            lines.append(f"    Sign match: {a['sign_matches']}/{a['total_signs']} ({a['align_score']:.0%}), "
                         f"consec: {a['consecutive_lines']}/{a['num_frag_lines']}")
            if a["description"]:
                lines.append(f"    Description: {a['description']}")
            lines.append(f"    View: https://www.ebl.lmu.de/library/{a['fragment_id']}")
            lines.append("")

    lines.append("-" * 72)
    lines.append(f"  LOW CONFIDENCE: {len(low)} fragments (weak positional match)")
    lines.append(f"  Full data saved to: data/fragments/alignments.json")
    lines.append("-" * 72)

    output_path = OUTPUT_DIR / "alignments.md"
    output_path.write_text("\n".join(lines))

    # Save full data
    json_path = FRAGMENTS_DIR / "alignments.json"
    json_path.write_text(json.dumps(alignments, indent=2, ensure_ascii=False))

    log.info("Report written to %s", output_path)
    log.info("Full data saved to %s", json_path)
    log.info("Done in %.1fs", time.time() - t_start)

    print(f"\nResults: {len(high)} HIGH, {len(medium)} MEDIUM, {len(low)} LOW confidence alignments")
    print(f"Report: {output_path}")


if __name__ == "__main__":
    main()
