"""
Ensemble Classifier — Combine multiple statistical methods to identify Gilgamesh fragments.

Methods:
1. Standard n-gram overlap (existing)
2. TF-IDF weighted n-gram matching (upweights rare signs)
3. Gilgamesh-distinctive vocabulary scoring (signs overrepresented in Gilgamesh)
4. Metadata scoring (provenance, script, format)

Final score = weighted combination of all methods.
Only fragments scoring high across MULTIPLE methods are flagged.
"""

import json
import logging
import math
import time
from collections import Counter
from pathlib import Path

from tqdm import tqdm

if __package__:
    from . import corpus, report
    from .retrieval import (configure_logging, ensemble_score, priority_level, ranking_options,
                             reference_flags, shortlist, supporting_signals)
else:
    import corpus
    import report
    from retrieval import (configure_logging, ensemble_score, priority_level, ranking_options,
                             reference_flags, shortlist, supporting_signals)

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"

log = logging.getLogger("ensemble")


def build_distinctive_vocabulary(ch_corpus, gilg_prefix="/L/1/4/"):
    """Find signs that are statistically overrepresented in Gilgamesh vs the corpus.

    Compare the log ratio of smoothed relative frequencies inside and outside Gilgamesh.
    """
    log.info("Building Gilgamesh-distinctive vocabulary...")

    # Count sign frequencies in Gilgamesh vs everything else
    gilg_signs = Counter()
    other_signs = Counter()
    gilg_total = 0
    other_total = 0

    for ch_id, doc in ch_corpus.documents.items():
        if isinstance(doc.signs, str):
            signs_str = doc.signs
        elif isinstance(doc.signs, list):
            signs_str = "\n".join(s for s in doc.signs if s is not None)
        else:
            signs_str = ""
        for line in signs_str.split("\n"):
            for sign in line.strip().split():
                if sign == "X":
                    continue
                if gilg_prefix in ch_id:
                    gilg_signs[sign] += 1
                    gilg_total += 1
                else:
                    other_signs[sign] += 1
                    other_total += 1

    log.info("  Gilgamesh: %d total signs, %d unique", gilg_total, len(gilg_signs))
    log.info("  Other texts: %d total signs, %d unique", other_total, len(other_signs))

    # Positive values mean a sign is relatively more frequent in Gilgamesh.
    distinctive = {}
    all_signs = set(gilg_signs.keys()) | set(other_signs.keys())

    for sign in all_signs:
        g_count = gilg_signs.get(sign, 0)
        o_count = other_signs.get(sign, 0)

        # Smoothed frequencies
        g_freq = (g_count + 1) / (gilg_total + len(all_signs))
        o_freq = (o_count + 1) / (other_total + len(all_signs))

        # Log ratio: positive = more common in Gilgamesh
        ratio = math.log2(g_freq / o_freq)

        # Only keep signs that appear at least a few times in Gilgamesh
        if g_count >= 3 and ratio > 0.5:
            distinctive[sign] = {
                "ratio": ratio,
                "gilg_count": g_count,
                "other_count": o_count,
                "gilg_freq": g_freq,
            }

    # Sort by distinctiveness
    sorted_signs = sorted(distinctive.items(), key=lambda x: -x[1]["ratio"])

    log.info("  Found %d Gilgamesh-distinctive signs (log ratio > 0.5)", len(distinctive))
    log.info("  Top 10 most distinctive:")
    for sign, info in sorted_signs[:10]:
        log.info("    %s: ratio=%.2f, gilg=%d, other=%d",
                 sign, info["ratio"], info["gilg_count"], info["other_count"])

    return distinctive


def score_distinctive_vocab(frag_signs: str, distinctive: dict) -> tuple[float, int, list]:
    """Score a fragment by how many Gilgamesh-distinctive signs it contains."""
    if not frag_signs:
        return 0.0, 0, []

    frag_sign_set = set()
    for line in frag_signs.split("\n"):
        for sign in line.strip().split():
            if sign != "X":
                frag_sign_set.add(sign)

    if not frag_sign_set:
        return 0.0, 0, []

    hits = []
    total_weight = 0.0
    for sign in sorted(frag_sign_set):
        if sign in distinctive:
            ratio = distinctive[sign]["ratio"]
            total_weight += ratio
            hits.append((sign, ratio))

    hits.sort(key=lambda x: (-x[1], x[0]))

    # Normalize by fragment size
    score = total_weight / len(frag_sign_set) if frag_sign_set else 0
    return score, len(hits), hits


def score_metadata(frag_data: dict) -> tuple[float, list]:
    """Score a fragment based on metadata features that correlate with Gilgamesh."""
    score = 0.0
    reasons = []

    collection = frag_data.get("collection", "").lower()
    description = frag_data.get("description", "").lower()
    genres = frag_data.get("genres", [])

    # Provenance: Kuyunjik (Nineveh) is where most Gilgamesh tablets were found
    if collection == "kuyunjik":
        score += 0.3
        reasons.append("Kuyunjik provenance (+0.3)")
    elif collection == "babylon":
        score += 0.15
        reasons.append("Babylon provenance (+0.15)")

    # Script: Neo-Assyrian is the expected script for SB Gilgamesh
    if "neo-assyrian" in description:
        score += 0.1
        reasons.append("Neo-Assyrian script (+0.1)")
    elif "late babylonian" in description:
        score += 0.05
        reasons.append("Late Babylonian script (+0.05)")

    # Genre: literary/canonical is good, letter/admin is bad
    genre_cats = []
    for g in genres:
        genre_cats.extend(g.get("category", []))

    if not genre_cats:
        score += 0.1  # Unclassified — could be anything
        reasons.append("No genre (unclassified, +0.1)")
    elif "Literature" in genre_cats or "CANONICAL" in genre_cats:
        score += 0.2
        reasons.append("Literary genre (+0.2)")
    elif "Letter" in genre_cats or "Administrative" in genre_cats or "Legal" in genre_cats:
        score -= 0.2
        reasons.append("Non-literary genre (-0.2)")

    # Description keywords
    if "uncertain" in description or "unidentified" in description:
        score += 0.1
        reasons.append("Described as uncertain/unidentified (+0.1)")
    if "mythological" in description or "literary" in description:
        score += 0.15
        reasons.append("Described as mythological/literary (+0.15)")

    return round(min(max(score, 0.0), 1.0), 2), reasons


def rank_matches(matches):
    """Use a stable secondary key for equal scores across the eBL corpus."""
    ranked = sorted(matches.items(), key=lambda item: (-item[1], item[0]))
    gilgamesh = [(i, score) for i, (chapter, score) in enumerate(ranked, 1)
                  if chapter.startswith("/L/1/4/")]
    if not gilgamesh:
        raise ValueError("The corpus contains no Gilgamesh chapters")
    rank, score = gilgamesh[0]
    return rank, sum(i <= 5 for i, _ in gilgamesh), score, ranked[0]


def main(*, skip_unavailable=False):
    t_start = time.time()
    ch_corpus = corpus.chapters()
    distinctive = build_distinctive_vocabulary(ch_corpus)
    hunt = json.loads((FRAGMENTS_DIR / "all_candidates.json").read_text())
    top = shortlist(hunt["new_discoveries"])
    log.info("Scoring %d candidates against %d chapters", len(top), len(ch_corpus))

    records = corpus.load_selected(top, skip_unavailable=skip_unavailable)
    # Keep matching sequential because the library updates its TF-IDF encoder.
    results = []
    for candidate, frag_model, frag_data in tqdm(records, desc="Scoring"):
        fid = candidate["fragment_id"]
        gilg_rank_std, gilg_in_top5_std, gilg_score_std, (_, top_score_std) = rank_matches(
            ch_corpus.match(frag_model, length_weighting=True)
        )
        gilg_rank_tfidf, gilg_in_top5_tfidf, gilg_score_tfidf, (top_id_tfidf, top_score_tfidf) = rank_matches(
            ch_corpus.match_tf_idf(frag_model)
        )
        vocab_score, vocab_hits, vocab_details = score_distinctive_vocab(frag_model.signs, distinctive)
        meta_score, meta_reasons = score_metadata(frag_data)

        # Check for existing identification
        refs = frag_data.get("references", [])
        trad_refs = frag_data.get("traditionalReferences", [])
        notes = frag_data.get("notes", {})
        notes_text = notes.get("text", "") if isinstance(notes, dict) else ""
        all_ref_text = " ".join(
            [r.get("notes", "") + r.get("id", "") for r in refs] + trad_refs + [notes_text]
        ).lower()
        already_known, ruled_out = reference_flags(all_ref_text)

        methods_agreeing = supporting_signals(gilg_rank_std, gilg_rank_tfidf, vocab_hits, meta_score)
        ensemble = round(ensemble_score(
            gilg_rank_std, gilg_in_top5_std, gilg_rank_tfidf, gilg_in_top5_tfidf,
            vocab_score, meta_score, methods_agreeing,
        ), 3)
        level = priority_level(ensemble, methods_agreeing)

        results.append({
            "fragment_id": fid,
            "ensemble_score": ensemble,
            "level": level,
            "methods_agreeing": methods_agreeing,
            "already_known": already_known,
            "ruled_out": ruled_out,
            # Method details
            "m1_standard": {
                "gilg_rank": gilg_rank_std,
                "gilg_in_top5": gilg_in_top5_std,
                "gilg_score": round(gilg_score_std, 4),
                "top_score": round(top_score_std, 4),
            },
            "m2_tfidf": {
                "gilg_rank": gilg_rank_tfidf,
                "gilg_in_top5": gilg_in_top5_tfidf,
                "gilg_score": round(gilg_score_tfidf, 4),
                "top_score": round(top_score_tfidf, 4),
                "top_match": top_id_tfidf,
            },
            "m3_vocab": {
                "score": round(vocab_score, 3),
                "hits": vocab_hits,
                "top_signs": [(s, round(r, 2)) for s, r in vocab_details[:5]],
            },
            "m4_metadata": {
                "score": round(meta_score, 2),
                "reasons": meta_reasons,
            },
            "description": frag_data.get("description", "")[:80],
            "notes": notes_text[:100],
            "collection": frag_data.get("collection", ""),
            "hunt_tablet": candidate.get("tablet", "?"),
        })

        if level in ("VERY HIGH", "HIGH") and not already_known and not ruled_out:
            log.info("  %s [%s %.3f] %d/4 signals | std=#%d tfidf=#%d vocab=%d meta=%.2f",
                     fid, level, ensemble, methods_agreeing,
                     gilg_rank_std, gilg_rank_tfidf, vocab_hits, meta_score)

    results.sort(key=lambda r: (-r["ensemble_score"], r["fragment_id"]))
    json_path = FRAGMENTS_DIR / "ensemble.json"
    json_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "ensemble.md").write_text(report.render_ensemble(results))
    log.info("Scored %d fragments in %.1fs", len(results), time.time() - t_start)


if __name__ == "__main__":
    args = ranking_options(__doc__)
    configure_logging(log)
    main(skip_unavailable=args.skip_unavailable)
