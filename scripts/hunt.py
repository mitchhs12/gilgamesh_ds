"""
Hunt for unidentified Gilgamesh fragments in the eBL Fragmentarium.

Uses the ebl-ngram-matcher to compare each Standard Babylonian Gilgamesh tablet
against all ~36,000 transliterated fragments. High-scoring matches that aren't
already catalogued as Gilgamesh are candidate new identifications.

Parallelized:
- Tablet matching: ThreadPoolExecutor (4 workers)
- Corpus link API checks: ThreadPoolExecutor (4 workers)
"""

import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tqdm import tqdm

if __package__:
    from . import corpus, report
    from .retrieval import configure_logging
else:
    import corpus
    import report
    from retrieval import configure_logging

log = logging.getLogger("hunt")

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"

SB_TABLETS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

SCORE_THRESHOLD = 0.5       # strong match threshold
MAX_MATCH_WORKERS = 4       # parallel tablet matching
MAX_API_WORKERS = 4         # parallel corpus link checks


def match_tablet(tablet_name, chapter, fragment_corpus) -> list:
    """Match a tablet once, keeping the overlap counts needed by both rankers."""
    scores = fragment_corpus.match(chapter, include_overlaps=True, length_weighting=True)
    high = scores[scores["score"] >= SCORE_THRESHOLD]
    log.info("Tablet %s: %d/%d fragments at or above %.2f",
             tablet_name, len(high), len(scores), SCORE_THRESHOLD)
    return [
        {
            "fragment_id": fragment_id,
            "tablet": tablet_name,
            "score": float(row["score"]),
            "overlap_size": int(row["overlap_size"]),
        }
        for fragment_id, row in high.iterrows()
    ]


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
    corpus_data = corpus.fragment_links(candidate["fragment_id"])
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

    fragment_corpus = corpus.fragments()
    chapter_corpus = corpus.chapters()
    log.info("Loaded %d fragments and %d chapters", len(fragment_corpus), len(chapter_corpus))

    # Preserve tablet order to break equal-score ties consistently. A failed
    # request or missing tablet must not silently produce a partial report.
    t_match = time.time()
    all_candidates = []
    with ThreadPoolExecutor(max_workers=MAX_MATCH_WORKERS) as executor:
        jobs = [
            executor.submit(match_tablet, name, chapter_corpus.documents.at[f"/L/1/4/SB/{name}"], fragment_corpus)
            for name in SB_TABLETS
        ]
        for name, job in zip(SB_TABLETS, jobs):
            records = job.result()
            path = FRAGMENTS_DIR / f"matches_SB_{name}.json"
            path.write_text(json.dumps(records, indent=2))
            all_candidates.extend(records)

    log.info("Matching done: %d raw candidates in %.1fs",
             len(all_candidates), time.time() - t_match)

    # Deduplicate — keep highest score per fragment
    seen = {}
    for c in all_candidates:
        fid = c["fragment_id"]
        if fid not in seen or c["score"] > seen[fid]["score"]:
            seen[fid] = c
    unique = sorted(seen.values(), key=lambda x: (-x["score"], x["fragment_id"]))
    log.info("Deduplicated to %d unique fragments", len(unique))

    # Step 3: Check corpus links in parallel
    log.info("STEP 3/4: Checking corpus links (%d threads)...", MAX_API_WORKERS)
    t_check = time.time()

    new_discoveries = []
    already_known = []

    with ThreadPoolExecutor(max_workers=MAX_API_WORKERS) as executor:
        checked = executor.map(check_single_candidate, unique)
        for row in tqdm(checked, total=len(unique), desc="Checking corpus links"):
            if row["is_gilgamesh"]:
                already_known.append(row)
            else:
                new_discoveries.append(row)

    log.info("Corpus check done in %.1fs", time.time() - t_check)
    log.info("Already known Gilgamesh: %d", len(already_known))
    log.info("NEW CANDIDATES: %d", len(new_discoveries))

    # Keep the legacy field name for clients reading prior search snapshots.
    hunt = {
        "new_discoveries": new_discoveries,
        "already_known": already_known,
        "metadata": {
            "fragments_searched": len(fragment_corpus),
            "score_threshold": SCORE_THRESHOLD,
            "length_weighted": True,
            "runtime_seconds": round(time.time() - t_start, 1),
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
    }
    data_path = FRAGMENTS_DIR / "all_candidates.json"
    data_path.write_text(json.dumps(hunt, indent=2))
    (OUTPUT_DIR / "fragment_candidates.md").write_text(report.render_fragment_candidates(hunt))
    log.info("Full data saved to %s", data_path)


if __name__ == "__main__":
    configure_logging(log)
    main()
