"""Rank shortlisted fragments against the eBL chapter corpus by n-gram overlap.

The legacy JSON field "probability" stores a heuristic ranking score. It is
uncalibrated and should only be used to prioritise manual review.
"""

import json
import logging
import time
from pathlib import Path

from tqdm import tqdm

if __package__:
    from . import corpus, report
    from .retrieval import configure_logging, ranking_options, shortlist
else:
    import corpus
    import report
    from retrieval import configure_logging, ranking_options, shortlist

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"

log = logging.getLogger("classify")

GILGAMESH_PREFIX = "/L/1/4/"


def is_gilgamesh_chapter(chapter_id: str) -> bool:
    return GILGAMESH_PREFIX in chapter_id


def classify_fragment(frag_model, ch_corpus, frag_id: str) -> dict:
    """Match a fragment against all chapters and compute a Gilgamesh ranking score."""
    results = ch_corpus.match(frag_model, length_weighting=True)

    total_chapters = len(results)
    ranked = sorted(results.items(), key=lambda x: (-x[1], x[0]))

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
        raise ValueError("The corpus contains no Gilgamesh chapters")

    # Combine ranking signals
    # 1. Rank-based: where does the best Gilgamesh chapter fall?
    rank_score = 1.0 - (best_gilg_rank - 1) / total_chapters

    # 2. Score ratio: how close is Gilgamesh score to the top match?
    score_ratio = best_gilg_score / top_score if top_score > 0 else 0

    # 3. Dominance: what fraction of top-10 are Gilgamesh?
    dominance = gilg_in_top10 / 10

    # Weighted, uncalibrated ranking score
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


def main(*, skip_unavailable=False):
    t_start = time.time()
    log.info("=" * 50)
    log.info("FRAGMENT CLASSIFIER — ALL-CORPUS RANKING")
    log.info("=" * 50)

    ch_corpus = corpus.chapters()
    hunt = json.loads((FRAGMENTS_DIR / "all_candidates.json").read_text())
    top = shortlist(hunt["new_discoveries"])
    log.info("Classifying %d fragments against %d chapters", len(top), len(ch_corpus))

    records = corpus.load_selected(top, skip_unavailable=skip_unavailable)
    results = []
    for candidate, model, _ in tqdm(records, desc="Classifying"):
        fid = candidate["fragment_id"]
        result = classify_fragment(model, ch_corpus, fid)
        result["hunt_overlap"] = candidate["overlap_size"]
        result["hunt_tablet"] = candidate["tablet"]
        results.append(result)

    results.sort(key=lambda r: (-r["probability"], r["fragment_id"]))
    json_path = FRAGMENTS_DIR / "classification.json"
    json_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "classification.md").write_text(report.render_classification(results))
    log.info("Classified %d fragments in %.1fs", len(results), time.time() - t_start)


if __name__ == "__main__":
    args = ranking_options(__doc__)
    configure_logging(log)
    main(skip_unavailable=args.skip_unavailable)
