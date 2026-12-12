"""Shared rules for screening fragments and ranking the shortlist."""

import argparse
import logging
import re
from pathlib import Path


def ranking_options(description: str) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--skip-unavailable", action="store_true",
        help="Log and skip selected fragment records returning HTTP 403 or 404, without backfilling.",
    )
    return parser.parse_args()


def configure_logging(log: logging.Logger) -> None:
    """Set up file and console logging only for the command-line entry points."""
    directory = Path(__file__).resolve().parents[1] / "logs"
    directory.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
        handlers=[logging.FileHandler(directory / f"{log.name}.log", mode="w"), logging.StreamHandler()],
    )


def shortlist(candidates: list[dict]) -> list[dict]:
    """Break ties deterministically, including ties at the 100-record cutoff."""
    eligible = (row for row in candidates if row["overlap_size"] >= 5)
    return sorted(eligible, key=lambda r: (-r["overlap_size"], -r["score"], r["fragment_id"]))[:100]


def reference_flags(text: str) -> tuple[bool, bool]:
    """Return (already_known, ruled_out) heuristics, not verified identifications."""
    text = text.casefold()
    # A negative citation contains the same stem as a positive mention.
    if re.search(r"\b(?:not|nicht)\s+gilgam", text):
        return False, True
    return any(term in text for term in ("gilgam", "bge", "george gilg")), False


def supporting_signals(standard_rank: int, tfidf_rank: int, vocab_hits: int, metadata_score: float) -> int:
    """Count votes using the metadata precision written to the JSON report."""
    return sum((standard_rank <= 5, tfidf_rank <= 5, vocab_hits >= 3, round(metadata_score, 2) >= 0.20))


def ensemble_score(standard_rank, standard_top5, tfidf_rank, tfidf_top5,
                   vocabulary, metadata, votes):
    """Combine rank and dominance with lexical and catalogue evidence."""
    def overlap(rank, in_top_five):
        quality = 1.0 if rank == 1 else 0.7 if rank <= 3 else 0.3 if rank <= 10 else 0.0
        return 0.6 * quality + 0.4 * (in_top_five / 5)

    score = (0.25 * overlap(standard_rank, standard_top5)
             + 0.30 * overlap(tfidf_rank, tfidf_top5)
             + 0.25 * min(vocabulary / 2.0, 1.0)
             + 0.20 * metadata)
    if votes == 4:
        return min(1.0, score * 1.15)
    return score * 0.7 if votes <= 1 else score


def priority_level(score: float, methods_agreeing: int) -> str:
    """Assign a review priority using the published, three-decimal score."""
    if methods_agreeing >= 3:
        if score >= 0.65:
            return "VERY HIGH"
        if score >= 0.50:
            return "HIGH"
    return "MEDIUM" if score >= 0.35 else "LOW"
