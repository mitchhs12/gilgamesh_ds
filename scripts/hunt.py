"""
Hunt for unidentified Gilgamesh fragments in the eBL Fragmentarium.

Uses the ebl-ngram-matcher to compare each Standard Babylonian Gilgamesh tablet
against all ~36,000 transliterated fragments. High-scoring matches that aren't
already catalogued as Gilgamesh are candidate new identifications.

Parallelized:
- Tablet matching: ThreadPoolExecutor (4 workers)
- Corpus link API checks: ThreadPoolExecutor (20 workers)
"""

import json
import logging
import pickle
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from tqdm import tqdm

from ebl_ngrams import FragmentCorpus, ChapterModel

LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "hunt.log"

log = logging.getLogger("hunt")
log.setLevel(logging.INFO)

# Log to file
file_handler = logging.FileHandler(LOG_FILE, mode="w")
file_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
log.addHandler(file_handler)

# Also log to console
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
log.addHandler(console_handler)

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
CACHE_DIR = DATA_DIR / "cache"

BASE_URL = "https://www.ebl.lmu.de/api"
SB_TABLETS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

SCORE_THRESHOLD = 0.5       # strong match threshold
MAX_MATCH_WORKERS = 4       # parallel tablet matching
MAX_API_WORKERS = 20        # parallel corpus link checks


def load_or_cache(name: str, loader):
    """Load data from cache or fetch and cache it."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{name}.pkl"

    if cache_path.exists():
        log.info("Loading %s from cache...", name)
        with open(cache_path, "rb") as f:
            return pickle.load(f)

    log.info("Fetching %s from eBL API (may take a few minutes)...", name)
    data = loader()
    with open(cache_path, "wb") as f:
        pickle.dump(data, f)
    log.info("Cached %s to %s", name, cache_path)
    return data


def match_tablet(tablet_name: str, fragment_corpus: FragmentCorpus) -> list:
    """Match a single Gilgamesh tablet against all fragments."""
    log.info("Tablet %s: loading chapter...", tablet_name)
    chapter_path = f"/L/1/4/SB/{tablet_name}"

    try:
        chapter = load_or_cache(
            f"gilgamesh_SB_{tablet_name}",
            lambda path=chapter_path: ChapterModel.load(path)
        )
    except Exception as e:
        log.error("Tablet %s: failed to load — %s", tablet_name, e)
        return []

    log.info("Tablet %s: matching against %d fragments (scores only, fast pass)...",
             tablet_name, len(fragment_corpus))

    try:
        # Fast pass: scores only, with length weighting (trigrams count more)
        scores = fragment_corpus.match(chapter, length_weighting=True)
    except Exception as e:
        log.error("Tablet %s: matching failed — %s", tablet_name, e)
        return []

    # Filter by threshold
    high = scores[scores >= SCORE_THRESHOLD]
    log.info("Tablet %s: %d/%d fragments above %.2f threshold",
             tablet_name, len(high), len(scores), SCORE_THRESHOLD)

    if len(high) == 0:
        return []

    # Second pass: get overlaps only for high-scoring fragments
    log.info("Tablet %s: fetching overlap details for %d candidates...",
             tablet_name, len(high))
    try:
        detailed = fragment_corpus.match(chapter, include_overlaps=True, length_weighting=True)
        detailed = detailed.loc[high.index]
    except Exception:
        # Fallback: just use scores without overlap details
        detailed = None

    records = []
    for frag_id, score in high.items():
        record = {
            "fragment_id": frag_id,
            "tablet": tablet_name,
            "score": float(score),
        }
        if detailed is not None and frag_id in detailed.index:
            record["overlap_size"] = int(detailed.loc[frag_id, "overlap_size"])
        records.append(record)

    # Top 5
    top5 = sorted(records, key=lambda r: -r["score"])[:5]
    for r in top5:
        log.info("Tablet %s:   %s score=%.4f overlap=%s",
                 tablet_name, r["fragment_id"], r["score"],
                 r.get("overlap_size", "?"))

    # Save per-tablet results
    results_path = FRAGMENTS_DIR / f"matches_SB_{tablet_name}.json"
    results_path.write_text(json.dumps(records, indent=2))

    return records


# --- Corpus link checking ---

def check_fragment_corpus_links(museum_number: str) -> dict:
    """Check which corpus texts a fragment is already linked to."""
    try:
        resp = requests.get(
            f"{BASE_URL}/fragments/{museum_number}/corpus", timeout=15
        )
        if resp.status_code == 200:
            return resp.json()
    except requests.RequestException:
        pass
    return {"manuscriptAttestations": [], "uncertainFragmentAttestations": []}


def is_gilgamesh_fragment(corpus_data: dict) -> bool:
    """Check if any corpus link points to Gilgamesh (L/1/4)."""
    for key in ("manuscriptAttestations", "uncertainFragmentAttestations"):
        for att in corpus_data.get(key, []):
            text = att.get("text", {})
            if (text.get("genre") == "L" and
                text.get("category") == 1 and
                text.get("index") == 4):
                return True
    return False


def describe_corpus_links(corpus_data: dict) -> str:
    """Human-readable description of what texts a fragment is linked to."""
    attestations = corpus_data.get("manuscriptAttestations", [])
    uncertain = corpus_data.get("uncertainFragmentAttestations", [])

    if not attestations and not uncertain:
        return "UNIDENTIFIED (no corpus links)"

    descriptions = []
    for att in attestations:
        text = att.get("text", {})
        descriptions.append(f"{text.get('genre','?')}/{text.get('category','?')}/{text.get('index','?')} ({text.get('name','?')})")
    for att in uncertain:
        text = att.get("text", {})
        descriptions.append(f"{text.get('genre','?')}/{text.get('category','?')}/{text.get('index','?')} ({text.get('name','?')}) [uncertain]")

    return "; ".join(descriptions)


def check_single_candidate(candidate: dict) -> dict:
    """Check corpus links for one candidate. Returns enriched dict."""
    corpus_data = check_fragment_corpus_links(candidate["fragment_id"])
    candidate["corpus_links"] = describe_corpus_links(corpus_data)
    candidate["is_gilgamesh"] = is_gilgamesh_fragment(corpus_data)
    return candidate


# --- Main ---

def main():
    FRAGMENTS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    t_start = time.time()

    log.info("=" * 50)
    log.info("GILGAMESH FRAGMENT HUNTER")
    log.info("=" * 50)

    # Step 1: Load fragment corpus
    log.info("STEP 1/4: Loading fragment corpus...")
    fragment_corpus = load_or_cache(
        "fragment_corpus",
        lambda: FragmentCorpus.load(show_progress=True)
    )
    log.info("Loaded %d fragments (%.1fs elapsed)", len(fragment_corpus), time.time() - t_start)

    # Step 2: Match all 12 tablets in parallel
    log.info("STEP 2/4: Matching 12 tablets (%d workers)...", MAX_MATCH_WORKERS)
    t_match = time.time()

    all_candidates = []
    with ThreadPoolExecutor(max_workers=MAX_MATCH_WORKERS) as executor:
        futures = {
            executor.submit(match_tablet, name, fragment_corpus): name
            for name in SB_TABLETS
        }
        for future in as_completed(futures):
            tablet_name = futures[future]
            try:
                records = future.result()
                all_candidates.extend(records)
            except Exception as e:
                log.error("Tablet %s failed: %s", tablet_name, e)

    log.info("Matching done: %d raw candidates in %.1fs",
             len(all_candidates), time.time() - t_match)

    # Deduplicate — keep highest score per fragment
    seen = {}
    for c in all_candidates:
        fid = c["fragment_id"]
        if fid not in seen or c["score"] > seen[fid]["score"]:
            seen[fid] = c
    unique = sorted(seen.values(), key=lambda x: -x["score"])
    log.info("Deduplicated to %d unique fragments", len(unique))

    # Step 3: Check corpus links in parallel
    log.info("STEP 3/4: Checking corpus links (%d threads)...", MAX_API_WORKERS)
    t_check = time.time()

    new_discoveries = []
    already_known = []

    with ThreadPoolExecutor(max_workers=MAX_API_WORKERS) as executor:
        futures = {
            executor.submit(check_single_candidate, c): c["fragment_id"]
            for c in unique
        }
        for future in tqdm(as_completed(futures), total=len(futures), desc="Checking corpus links"):
            try:
                result = future.result()
                if result["is_gilgamesh"]:
                    already_known.append(result)
                else:
                    new_discoveries.append(result)
            except Exception as e:
                log.warning("Error checking %s: %s", futures[future], e)

    log.info("Corpus check done in %.1fs", time.time() - t_check)
    log.info("Already known Gilgamesh: %d", len(already_known))
    log.info("NEW CANDIDATES: %d", len(new_discoveries))

    # Step 4: Write report
    log.info("STEP 4/4: Writing results...")

    lines = []
    lines.append("=" * 72)
    lines.append("  GILGAMESH FRAGMENT HUNT \u2014 RESULTS")
    lines.append(f"  Date: {time.strftime('%Y-%m-%d %H:%M')}")
    lines.append(f"  Fragments searched: {len(fragment_corpus)}")
    lines.append(f"  Score threshold: {SCORE_THRESHOLD} (length-weighted overlap)")
    lines.append(f"  Runtime: {time.time() - t_start:.0f}s")
    lines.append("=" * 72)
    lines.append("")
    lines.append(f"Total high-scoring matches: {len(unique)}")
    lines.append(f"Already catalogued as Gilgamesh: {len(already_known)}")
    lines.append(f"NEW CANDIDATES: {len(new_discoveries)}")
    lines.append("")

    if new_discoveries:
        lines.append("-" * 72)
        lines.append("  NEW CANDIDATE FRAGMENTS")
        lines.append("  (High similarity to Gilgamesh but NOT currently linked)")
        lines.append("-" * 72)
        lines.append("")

        for c in sorted(new_discoveries, key=lambda x: -x["score"]):
            lines.append(f"  Fragment: {c['fragment_id']}")
            lines.append(f"  Best match: SB Tablet {c['tablet']} (score: {c['score']:.4f})")
            lines.append(f"  Overlap: {c.get('overlap_size', '?')} n-grams")
            lines.append(f"  Currently catalogued as: {c['corpus_links']}")
            lines.append(f"  eBL link: https://www.ebl.lmu.de/library/{c['fragment_id']}")
            lines.append("")

    lines.append("-" * 72)
    lines.append("  CONFIRMED GILGAMESH FRAGMENTS (already catalogued)")
    lines.append("-" * 72)
    lines.append("")

    for c in sorted(already_known, key=lambda x: -x["score"])[:50]:
        lines.append(f"  {c['fragment_id']}: Tablet {c['tablet']} (score: {c['score']:.4f})")
    if len(already_known) > 50:
        lines.append(f"  ... and {len(already_known) - 50} more")

    output_path = OUTPUT_DIR / "fragment_candidates.md"
    output_path.write_text("\n".join(lines))
    log.info("Report written to %s", output_path)

    json_path = FRAGMENTS_DIR / "all_candidates.json"
    json_path.write_text(json.dumps({
        "new_discoveries": new_discoveries,
        "already_known": already_known,
        "metadata": {
            "fragments_searched": len(fragment_corpus),
            "score_threshold": SCORE_THRESHOLD,
            "length_weighted": True,
            "runtime_seconds": round(time.time() - t_start, 1),
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
    }, indent=2))
    log.info("Full data saved to %s", json_path)
    log.info("Done in %.1fs total", time.time() - t_start)


if __name__ == "__main__":
    main()
