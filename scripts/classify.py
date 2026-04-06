"""
Fragment Classifier — Match candidates against ALL 198 literary texts in the eBL corpus.

For each candidate fragment:
1. Match it against every chapter in the corpus (not just Gilgamesh)
2. Rank all 198 chapters by similarity
3. Calculate: what % of the top matches are Gilgamesh?
4. Produce a proper probability score

If a fragment's top matches are dominated by Gilgamesh chapters,
it's likely Gilgamesh. If other texts rank higher, it's probably not.
"""

import json
import logging
import pickle
import time
from pathlib import Path

from tqdm import tqdm

from ebl_ngrams import ChapterCorpus, FragmentModel, FragmentCorpus

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
CACHE_DIR = DATA_DIR / "cache"

LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "classify.log"
log = logging.getLogger("classify")
log.setLevel(logging.INFO)
for handler in [logging.FileHandler(LOG_FILE, mode="w"), logging.StreamHandler()]:
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
    log.addHandler(handler)

GILGAMESH_PREFIX = "/L/1/4/"


def is_gilgamesh_chapter(chapter_id: str) -> bool:
    return GILGAMESH_PREFIX in chapter_id


def classify_fragment(frag_model, ch_corpus, frag_id: str) -> dict:
    """Match a fragment against all chapters and compute Gilgamesh probability."""
    results = ch_corpus.match(frag_model, length_weighting=True)

    total_chapters = len(results)
    ranked = list(results.items())

    # Top match
    top_id, top_score = ranked[0] if ranked else ("?", 0)

    # Find best Gilgamesh match
    best_gilg_rank = None
    best_gilg_id = None
    best_gilg_score = 0.0

    # Count Gilgamesh chapters in top N
    gilg_in_top5 = 0
    gilg_in_top10 = 0
    gilg_in_top20 = 0

    for rank, (ch_id, score) in enumerate(ranked):
        is_gilg = is_gilgamesh_chapter(ch_id)

        if is_gilg and best_gilg_rank is None:
            best_gilg_rank = rank + 1
            best_gilg_id = ch_id
            best_gilg_score = score

        if rank < 5 and is_gilg:
            gilg_in_top5 += 1
        if rank < 10 and is_gilg:
            gilg_in_top10 += 1
        if rank < 20 and is_gilg:
            gilg_in_top20 += 1

    if best_gilg_rank is None:
        best_gilg_rank = total_chapters

    # Compute probability metrics
    # 1. Rank-based: where does the best Gilgamesh chapter fall?
    rank_score = 1.0 - (best_gilg_rank - 1) / total_chapters

    # 2. Score ratio: how close is Gilgamesh score to the top match?
    score_ratio = best_gilg_score / top_score if top_score > 0 else 0

    # 3. Dominance: what fraction of top-10 are Gilgamesh?
    dominance = gilg_in_top10 / 10

    # Combined probability (weighted)
    probability = (
        0.40 * rank_score +        # Is Gilgamesh the top match?
        0.30 * score_ratio +        # How close to top?
        0.30 * dominance            # Does Gilgamesh dominate top-10?
    )

    # Confidence level
    if best_gilg_rank == 1 and gilg_in_top5 >= 3:
        level = "VERY HIGH"
    elif best_gilg_rank <= 3 and gilg_in_top5 >= 2:
        level = "HIGH"
    elif best_gilg_rank <= 10:
        level = "MEDIUM"
    elif best_gilg_rank <= 30:
        level = "LOW"
    else:
        level = "VERY LOW"

    return {
        "fragment_id": frag_id,
        "probability": probability,
        "level": level,
        "best_gilg_rank": best_gilg_rank,
        "best_gilg_chapter": best_gilg_id,
        "best_gilg_score": best_gilg_score,
        "top_match_id": top_id,
        "top_match_score": top_score,
        "is_top_gilgamesh": is_gilgamesh_chapter(top_id),
        "gilg_in_top5": gilg_in_top5,
        "gilg_in_top10": gilg_in_top10,
        "gilg_in_top20": gilg_in_top20,
        "score_ratio": score_ratio,
        "total_chapters": total_chapters,
        "top_10": [
            {"rank": i+1, "id": ch_id, "score": float(score),
             "is_gilgamesh": is_gilgamesh_chapter(ch_id)}
            for i, (ch_id, score) in enumerate(ranked[:10])
        ],
    }


def main():
    t_start = time.time()
    log.info("=" * 50)
    log.info("FRAGMENT CLASSIFIER — ALL-CORPUS RANKING")
    log.info("=" * 50)

    # Load chapter corpus
    log.info("Loading chapter corpus...")
    with open(CACHE_DIR / "chapter_corpus.pkl", "rb") as f:
        ch_corpus = pickle.load(f)
    log.info("Loaded %d chapters", len(ch_corpus))

    # Load fragment corpus (for loading individual fragments)
    log.info("Loading fragment corpus...")
    with open(CACHE_DIR / "fragment_corpus.pkl", "rb") as f:
        frag_corpus = pickle.load(f)

    # Load our candidates
    hunt = json.loads((FRAGMENTS_DIR / "all_candidates.json").read_text())
    candidates = hunt.get("new_discoveries", [])
    high_conf = [c for c in candidates if c.get("overlap_size", 0) >= 5]
    high_conf.sort(key=lambda x: -x.get("overlap_size", 0))
    top = high_conf[:100]

    log.info("Classifying %d candidates against all %d literary texts...", len(top), len(ch_corpus))

    # First, validate with known Gilgamesh fragment
    log.info("VALIDATION: K.19276 (known Gilgamesh)...")
    try:
        validation_frag = FragmentModel.load("K.19276")
        validation_result = classify_fragment(validation_frag, ch_corpus, "K.19276")
        log.info("  K.19276: probability=%.2f, level=%s, gilg_rank=#%d, top_match=%s",
                 validation_result["probability"], validation_result["level"],
                 validation_result["best_gilg_rank"], validation_result["top_match_id"])
        log.info("  Gilgamesh in top-5: %d/5, top-10: %d/10",
                 validation_result["gilg_in_top5"], validation_result["gilg_in_top10"])
    except Exception as e:
        log.error("Validation failed: %s", e)
        validation_result = None

    # Classify all candidates
    results = []
    for candidate in tqdm(top, desc="Classifying"):
        fid = candidate["fragment_id"]
        try:
            frag_model = FragmentModel.load(fid)
            result = classify_fragment(frag_model, ch_corpus, fid)
            result["hunt_overlap"] = candidate.get("overlap_size", 0)
            result["hunt_tablet"] = candidate.get("tablet", "?")
            results.append(result)

            if result["level"] in ("VERY HIGH", "HIGH"):
                log.info("  %s [%s %.0f%%] gilg_rank=#%d, top=%s (%.3f), gilg_score=%.3f",
                         fid, result["level"], result["probability"]*100,
                         result["best_gilg_rank"], result["top_match_id"],
                         result["top_match_score"], result["best_gilg_score"])
        except Exception as e:
            log.warning("  %s: error — %s", fid, str(e)[:60])

    results.sort(key=lambda r: -r["probability"])

    very_high = [r for r in results if r["level"] == "VERY HIGH"]
    high = [r for r in results if r["level"] == "HIGH"]
    medium = [r for r in results if r["level"] == "MEDIUM"]
    low = [r for r in results if r["level"] == "LOW"]
    very_low = [r for r in results if r["level"] == "VERY LOW"]

    log.info("RESULTS: %d VERY HIGH, %d HIGH, %d MEDIUM, %d LOW, %d VERY LOW",
             len(very_high), len(high), len(medium), len(low), len(very_low))

    # Write report
    lines = []
    lines.append("=" * 72)
    lines.append("  FRAGMENT CLASSIFICATION — ALL-CORPUS PROBABILITY RANKING")
    lines.append(f"  Fragments classified: {len(results)}")
    lines.append(f"  Literary texts in corpus: {len(ch_corpus)}")
    lines.append(f"  Runtime: {time.time() - t_start:.0f}s")
    lines.append("=" * 72)
    lines.append("")
    lines.append("Method: Each fragment is matched against ALL 198 literary chapters")
    lines.append("in the eBL corpus (not just Gilgamesh). The probability reflects")
    lines.append("whether Gilgamesh ranks as the best match vs all other known texts.")
    lines.append("")
    lines.append("Probability = weighted combination of:")
    lines.append("  - Rank position (is Gilgamesh #1 or #50?)")
    lines.append("  - Score ratio (how close to the top match?)")
    lines.append("  - Top-10 dominance (how many of top 10 are Gilgamesh?)")
    lines.append("")

    if validation_result:
        lines.append("-" * 72)
        lines.append("  VALIDATION: K.19276 (confirmed Gilgamesh, Andrew George BGE 2003)")
        lines.append(f"  Probability: {validation_result['probability']:.0%}")
        lines.append(f"  Gilgamesh rank: #{validation_result['best_gilg_rank']} of {validation_result['total_chapters']}")
        lines.append(f"  Gilgamesh in top-5: {validation_result['gilg_in_top5']}/5")
        lines.append(f"  Top match: {validation_result['top_match_id']} ({validation_result['top_match_score']:.3f})")
        lines.append("-" * 72)
        lines.append("")

    for r in results:
        if r["level"] in ("VERY LOW",):
            continue

        lines.append("-" * 72)
        tag = "★" if r["level"] in ("VERY HIGH", "HIGH") else " "
        lines.append(f"  {tag} {r['fragment_id']}   Probability: {r['probability']:.0%}   [{r['level']}]")
        lines.append(f"    Gilgamesh rank: #{r['best_gilg_rank']} of {r['total_chapters']} texts")
        lines.append(f"    Best Gilgamesh match: {r['best_gilg_chapter']} (score: {r['best_gilg_score']:.3f})")
        lines.append(f"    #1 overall match: {r['top_match_id']} (score: {r['top_match_score']:.3f})")
        lines.append(f"    Gilgamesh in top-5: {r['gilg_in_top5']}/5 | top-10: {r['gilg_in_top10']}/10")
        lines.append(f"    Hunt: matched Tablet {r['hunt_tablet']}, overlap={r['hunt_overlap']} ngrams")
        lines.append(f"    Top 10 matches:")
        for m in r["top_10"]:
            gilg_marker = " ← GILGAMESH" if m["is_gilgamesh"] else ""
            lines.append(f"      #{m['rank']:>2}  {m['score']:.4f}  {m['id']}{gilg_marker}")
        lines.append("")

    lines.append("-" * 72)
    lines.append(f"  VERY LOW confidence (Gilgamesh not in top 30): {len(very_low)} fragments")
    lines.append("-" * 72)

    output_path = OUTPUT_DIR / "classification.md"
    output_path.write_text("\n".join(lines))

    json_path = FRAGMENTS_DIR / "classification.json"
    json_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))

    log.info("Report: %s", output_path)
    log.info("Done in %.1fs", time.time() - t_start)
    print(f"\nVERY HIGH: {len(very_high)} | HIGH: {len(high)} | MEDIUM: {len(medium)} | LOW: {len(low)} | VERY LOW: {len(very_low)}")
    print(f"Report: {output_path}")


if __name__ == "__main__":
    main()
