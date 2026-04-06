"""
Positional ATF Alignment v2 — Properly align fragments to Gilgamesh text lines.

Uses the chapter endpoint which has manuscript ATF readings properly mapped to
text line numbers. Compares fragment ATF readings against manuscript readings
at each line position.

Generates a visual side-by-side alignment for inspection.
"""

import json
import logging
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote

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
LOG_FILE = LOG_DIR / "align_v2.log"
log = logging.getLogger("align_v2")
log.setLevel(logging.INFO)
for handler in [logging.FileHandler(LOG_FILE, mode="w"), logging.StreamHandler()]:
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
    log.addHandler(handler)

MAX_WORKERS = 10


def tokenize_atf(atf_line: str) -> set[str]:
    """Extract meaningful reading tokens from an ATF line.
    Strips brackets, damage markers, and normalizes."""
    # Remove structural markers
    line = re.sub(r'@\w+', '', atf_line)          # @obverse etc
    line = re.sub(r'#note:.*', '', line)            # notes
    line = re.sub(r'\$.*', '', line)                # dollar lines
    line = re.sub(r'//.*', '', line)                # parallel refs
    line = re.sub(r'%\w+', '', line)                # language shifts

    # Remove brackets and damage markers but keep the readings
    line = re.sub(r'[[\](){}?!#*°\\]', '', line)
    line = re.sub(r'\.\.\.\s*', '', line)           # ellipsis

    # Split into tokens
    tokens = set()
    for token in line.split():
        token = token.strip('-&').lower()
        # Skip pure numbers, 'x' (unreadable), empty
        if not token or token == 'x' or token in ('$', '//', '@'):
            continue
        # Split on hyphens to get individual syllables
        for syllable in token.split('-'):
            syllable = syllable.strip()
            if syllable and syllable != 'x' and len(syllable) > 1:
                tokens.add(syllable)
    return tokens


def fetch_chapter_lines(tablet: str) -> list[dict] | None:
    """Fetch chapter data with manuscript ATF readings per text line."""
    cache_path = CACHE_DIR / f"chapter_atf_SB_{tablet}.json"
    if cache_path.exists():
        return json.loads(cache_path.read_text())

    url = f"{BASE_URL}/texts/L/1/4/chapters/Standard%20Babylonian/{quote(tablet)}"
    try:
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        log.error("Failed to fetch chapter %s: %s", tablet, e)
        return None

    chapter_lines = []
    for line_data in data.get("lines", []):
        line_num = line_data.get("number", "?")
        variants = line_data.get("variants", [])

        recon = ""
        ms_readings = []
        all_tokens = set()

        if variants:
            recon = variants[0].get("reconstruction", "")
            # Collect tokens from reconstruction
            all_tokens.update(tokenize_atf(recon))

            # Collect tokens from all manuscripts attesting this line
            for ms in variants[0].get("manuscripts", []):
                atf = ms.get("atf", "")
                ms_tokens = tokenize_atf(atf)
                all_tokens.update(ms_tokens)
                ms_readings.append(atf)

        chapter_lines.append({
            "number": line_num,
            "reconstruction": recon,
            "tokens": sorted(all_tokens),
            "ms_count": len(ms_readings),
        })

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(chapter_lines, ensure_ascii=False, indent=2))
    return chapter_lines


def parse_fragment_atf(atf: str) -> list[dict]:
    """Parse a fragment's ATF into lines with tokens."""
    lines = []
    for raw_line in atf.split("\n"):
        raw_line = raw_line.strip()
        # Skip structural lines
        if not raw_line or raw_line.startswith("@") or raw_line.startswith("$") or raw_line.startswith("#"):
            continue
        # Extract line number and content
        match = re.match(r"^(\d+'?\.)\s*(.*)", raw_line)
        if match:
            line_num = match.group(1)
            content = match.group(2)
            tokens = tokenize_atf(content)
            lines.append({
                "number": line_num,
                "content": content,
                "tokens": tokens,
            })
    return lines


def align_fragment(frag_lines: list[dict], chapter_lines: list[dict]) -> list[dict]:
    """Slide fragment across chapter and score each position."""
    if not frag_lines or not chapter_lines:
        return []

    frag_len = len(frag_lines)
    ch_len = len(chapter_lines)
    results = []

    for start in range(ch_len - frag_len + 1):
        total_shared = 0
        total_frag_tokens = 0
        line_details = []
        consecutive = 0
        max_consecutive = 0

        for fi in range(frag_len):
            ci = start + fi
            frag_tokens = frag_lines[fi]["tokens"]
            ch_tokens = set(chapter_lines[ci]["tokens"])

            shared = frag_tokens & ch_tokens
            n_shared = len(shared)
            n_frag = len(frag_tokens)

            total_shared += n_shared
            total_frag_tokens += n_frag

            line_score = n_shared / n_frag if n_frag > 0 else 0

            if n_shared >= 2 or (n_shared >= 1 and n_frag <= 2):
                consecutive += 1
                max_consecutive = max(max_consecutive, consecutive)
            else:
                consecutive = 0

            line_details.append({
                "frag_line": frag_lines[fi]["number"],
                "ch_line": chapter_lines[ci]["number"],
                "shared": sorted(shared),
                "frag_tokens": sorted(frag_tokens),
                "ch_tokens": sorted(ch_tokens)[:15],
                "score": line_score,
            })

        overall_score = total_shared / total_frag_tokens if total_frag_tokens > 0 else 0

        results.append({
            "start_line": chapter_lines[start]["number"],
            "end_line": chapter_lines[min(start + frag_len - 1, ch_len - 1)]["number"],
            "score": overall_score,
            "total_shared": total_shared,
            "total_tokens": total_frag_tokens,
            "max_consecutive": max_consecutive,
            "line_details": line_details,
        })

    results.sort(key=lambda r: (-r["max_consecutive"], -r["score"]))
    return results


def format_visual_alignment(frag_lines: list[dict], best: dict, tablet: str) -> str:
    """Generate a visual side-by-side alignment."""
    lines = []
    lines.append(f"  VISUAL ALIGNMENT — Tablet {tablet}, lines {best['start_line']}–{best['end_line']}")
    lines.append(f"  Score: {best['score']:.0%} ({best['total_shared']}/{best['total_tokens']} tokens)")
    lines.append(f"  Consecutive matching lines: {best['max_consecutive']}/{len(frag_lines)}")
    lines.append("")
    lines.append(f"  {'Fragment Line':<20} {'Shared Tokens':<30} {'Chapter Line'}")
    lines.append(f"  {'—'*18}   {'—'*28}   {'—'*18}")

    for detail in best["line_details"]:
        shared_str = ", ".join(detail["shared"][:6])
        if len(detail["shared"]) > 6:
            shared_str += "..."
        frag_tok_str = ", ".join(detail["frag_tokens"][:5])

        match_indicator = "✓" if detail["score"] >= 0.3 else " "

        lines.append(
            f"  {match_indicator} Frag {detail['frag_line']:<12} "
            f"  [{shared_str:<26}]  "
            f"Ch. line {detail['ch_line']}"
        )
        if detail["frag_tokens"] and not detail["shared"]:
            lines.append(f"    frag has: {frag_tok_str}")

    return "\n".join(lines)


def main():
    t_start = time.time()
    log.info("=" * 50)
    log.info("POSITIONAL ATF ALIGNMENT v2")
    log.info("=" * 50)

    # Load candidates
    hunt_path = FRAGMENTS_DIR / "all_candidates.json"
    hunt = json.loads(hunt_path.read_text())
    candidates = hunt.get("new_discoveries", [])
    high_conf = [c for c in candidates if c.get("overlap_size", 0) >= 5]
    high_conf.sort(key=lambda x: -x.get("overlap_size", 0))
    top = high_conf[:50]  # Top 50

    log.info("Top %d candidates selected", len(top))

    # Step 1: Fetch chapter ATF data
    log.info("STEP 1: Loading chapter ATF data...")
    chapters = {}
    for tablet in SB_TABLETS:
        ch = fetch_chapter_lines(tablet)
        if ch:
            chapters[tablet] = ch
            log.info("  Tablet %s: %d lines", tablet, len(ch))

    # Step 2: Fetch fragment data
    log.info("STEP 2: Fetching fragment data...")
    frag_ids = list(set(c["fragment_id"] for c in top))
    fragment_data = {}

    def fetch_frag(fid):
        try:
            resp = requests.get(f"{BASE_URL}/fragments/{fid}", timeout=20)
            if resp.status_code == 200:
                return fid, resp.json()
        except:
            pass
        return fid, None

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futures = {ex.submit(fetch_frag, fid): fid for fid in frag_ids}
        for f in tqdm(as_completed(futures), total=len(futures), desc="Fetching"):
            fid, data = f.result()
            if data:
                fragment_data[fid] = data

    log.info("Fetched %d/%d fragments", len(fragment_data), len(frag_ids))

    # Step 3: Align
    log.info("STEP 3: Running ATF alignment...")
    results = []

    for candidate in tqdm(top, desc="Aligning"):
        fid = candidate["fragment_id"]
        tablet = candidate["tablet"]

        if fid not in fragment_data or tablet not in chapters:
            continue

        frag = fragment_data[fid]
        atf = frag.get("atf", "")
        frag_lines = parse_fragment_atf(atf)

        if len(frag_lines) < 2:
            continue

        # Check references for existing Gilgamesh identification
        refs = frag.get("references", [])
        trad_refs = frag.get("traditionalReferences", [])
        notes = frag.get("notes", {})
        notes_text = notes.get("text", "") if isinstance(notes, dict) else ""
        all_ref_text = " ".join(
            [r.get("notes", "") + r.get("id", "") for r in refs]
            + trad_refs + [notes_text]
        ).lower()
        already_gilg = any(term in all_ref_text for term in ["gilgam", "bge", "george gilg"])

        alignments = align_fragment(frag_lines, chapters[tablet])
        if not alignments:
            continue

        best = alignments[0]

        # Classify
        if best["score"] >= 0.3 and best["max_consecutive"] >= 3 and best["total_shared"] >= 6:
            level = "HIGH"
        elif best["score"] >= 0.2 and best["max_consecutive"] >= 2:
            level = "MEDIUM"
        else:
            level = "LOW"

        visual = format_visual_alignment(frag_lines, best, tablet)

        results.append({
            "fragment_id": fid,
            "tablet": tablet,
            "description": frag.get("description", "")[:80],
            "already_known_gilgamesh": already_gilg,
            "level": level,
            "score": best["score"],
            "shared": best["total_shared"],
            "total": best["total_tokens"],
            "consecutive": best["max_consecutive"],
            "frag_lines": len(frag_lines),
            "best_start": best["start_line"],
            "best_end": best["end_line"],
            "visual": visual,
            "alt_positions": [
                {"lines": f"{a['start_line']}–{a['end_line']}",
                 "score": a["score"], "consec": a["max_consecutive"]}
                for a in alignments[1:3]
            ],
            "notes": notes_text[:100],
            "refs": all_ref_text[:150],
        })

        if level in ("HIGH", "MEDIUM"):
            tag = " [ALREADY KNOWN]" if already_gilg else ""
            log.info("  %s [%s] → Tablet %s lines %s–%s (%.0f%%, %d consec)%s",
                     fid, level, tablet, best["start_line"], best["end_line"],
                     best["score"]*100, best["max_consecutive"], tag)

    results.sort(key=lambda r: (
        0 if r["level"] == "HIGH" else 1 if r["level"] == "MEDIUM" else 2,
        -r["consecutive"], -r["score"]
    ))

    high = [r for r in results if r["level"] == "HIGH"]
    medium = [r for r in results if r["level"] == "MEDIUM"]
    low = [r for r in results if r["level"] == "LOW"]

    log.info("Results: %d HIGH, %d MEDIUM, %d LOW", len(high), len(medium), len(low))

    # Step 4: Write report with visual alignments
    log.info("STEP 4: Writing report...")

    out = []
    out.append("=" * 72)
    out.append("  ATF ALIGNMENT REPORT v2 — VISUAL INSPECTION")
    out.append(f"  Fragments analyzed: {len(results)}")
    out.append(f"  HIGH: {len(high)} | MEDIUM: {len(medium)} | LOW: {len(low)}")
    out.append(f"  Runtime: {time.time() - t_start:.0f}s")
    out.append("=" * 72)
    out.append("")
    out.append("Method: Fragment ATF transliterations aligned against chapter ATF")
    out.append("readings at each text line position. Tokens = syllabic readings")
    out.append("extracted from manuscript attestations, properly mapped to line numbers.")
    out.append("")

    for r in results:
        if r["level"] == "LOW":
            continue

        known_tag = " *** ALREADY IDENTIFIED AS GILGAMESH ***" if r["already_known_gilgamesh"] else ""
        out.append("-" * 72)
        out.append(f"  {r['fragment_id']} [{r['level']}]{known_tag}")
        out.append(f"  Description: {r['description']}")
        if r["notes"]:
            out.append(f"  Notes: {r['notes']}")
        out.append(f"  Link: https://www.ebl.lmu.de/library/{r['fragment_id']}")
        out.append("")
        out.append(r["visual"])
        out.append("")

    out.append("-" * 72)
    out.append(f"  LOW confidence: {len(low)} fragments (not shown)")
    out.append("-" * 72)

    output_path = OUTPUT_DIR / "alignments_v2.md"
    output_path.write_text("\n".join(out))

    json_path = FRAGMENTS_DIR / "alignments_v2.json"
    json_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))

    log.info("Report: %s", output_path)
    log.info("Done in %.1fs", time.time() - t_start)
    print(f"\nResults: {len(high)} HIGH, {len(medium)} MEDIUM, {len(low)} LOW")
    print(f"Report: {output_path}")


if __name__ == "__main__":
    main()
