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
import pickle
import time
from collections import Counter
from pathlib import Path

import requests
from tqdm import tqdm

from ebl_ngrams import FragmentCorpus, ChapterCorpus, FragmentModel

DATA_DIR = Path(__file__).parent.parent / "data"
FRAGMENTS_DIR = DATA_DIR / "fragments"
OUTPUT_DIR = Path(__file__).parent.parent / "output"
CACHE_DIR = DATA_DIR / "cache"

BASE_URL = "https://www.ebl.lmu.de/api"

LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "ensemble.log"
log = logging.getLogger("ensemble")
log.setLevel(logging.INFO)
for handler in [logging.FileHandler(LOG_FILE, mode="w"), logging.StreamHandler()]:
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
    log.addHandler(handler)


def build_distinctive_vocabulary(ch_corpus, gilg_prefix="/L/1/4/"):
    """Find signs that are statistically overrepresented in Gilgamesh vs the corpus.

    Uses log-likelihood ratio to identify signs that appear more often in Gilgamesh
    than expected given their overall frequency.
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

    # Calculate log-likelihood ratio for each sign
    # Signs with high positive LLR are overrepresented in Gilgamesh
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

    log.info("  Found %d Gilgamesh-distinctive signs (LLR > 0.5)", len(distinctive))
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
    for sign in frag_sign_set:
        if sign in distinctive:
            ratio = distinctive[sign]["ratio"]
            total_weight += ratio
            hits.append((sign, ratio))

    hits.sort(key=lambda x: -x[1])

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

    # No existing corpus links = unidentified
    # (We check this separately but include it as a signal)

    # Description keywords
    if "uncertain" in description or "unidentified" in description:
        score += 0.1
        reasons.append("Described as uncertain/unidentified (+0.1)")
    if "mythological" in description or "literary" in description:
        score += 0.15
        reasons.append("Described as mythological/literary (+0.15)")

    return min(max(score, 0.0), 1.0), reasons


def main():
    t_start = time.time()
    log.info("=" * 50)
    log.info("ENSEMBLE CLASSIFIER")
    log.info("=" * 50)

    # Load corpora
    log.info("Loading corpora...")
    with open(CACHE_DIR / "chapter_corpus.pkl", "rb") as f:
        ch_corpus = pickle.load(f)
    with open(CACHE_DIR / "fragment_corpus.pkl", "rb") as f:
        frag_corpus = pickle.load(f)
    log.info("Loaded %d chapters, %d fragments", len(ch_corpus), len(frag_corpus))

    # Build distinctive vocabulary
    distinctive = build_distinctive_vocabulary(ch_corpus)

    # Load our candidates
    hunt = json.loads((FRAGMENTS_DIR / "all_candidates.json").read_text())
    candidates = hunt.get("new_discoveries", [])
    high_conf = [c for c in candidates if c.get("overlap_size", 0) >= 5]
    high_conf.sort(key=lambda x: -x.get("overlap_size", 0))
    top = high_conf[:100]

    log.info("Scoring %d candidates with ensemble methods...", len(top))

    # PHASE A: Batch-load all fragment models and metadata in parallel
    log.info("Phase A: Loading fragment models and metadata in parallel...")
    frag_ids = list(set(c["fragment_id"] for c in top))

    from concurrent.futures import ThreadPoolExecutor, as_completed

    def load_fragment_all(fid):
        """Load both the fragment model (signs) and full API data."""
        model = None
        api_data = {}
        try:
            model = FragmentModel.load(fid)
        except Exception:
            pass
        try:
            resp = requests.get(f"{BASE_URL}/fragments/{fid}", timeout=15)
            if resp.status_code == 200:
                api_data = resp.json()
        except Exception:
            pass
        return fid, model, api_data

    frag_models = {}
    frag_api_data = {}
    with ThreadPoolExecutor(max_workers=15) as executor:
        futures = {executor.submit(load_fragment_all, fid): fid for fid in frag_ids}
        for f in tqdm(as_completed(futures), total=len(futures), desc="Loading fragments"):
            fid, model, api_data = f.result()
            if model:
                frag_models[fid] = model
            frag_api_data[fid] = api_data

    log.info("Loaded %d fragment models, %d API records", len(frag_models), len(frag_api_data))

    # PHASE B: Score all fragments (compute-bound, sequential but fast now)
    log.info("Phase B: Scoring all fragments...")
    results = []
    for candidate in tqdm(top, desc="Scoring"):
        fid = candidate["fragment_id"]
        if fid not in frag_models:
            continue

        frag_model = frag_models[fid]
        frag_data = frag_api_data.get(fid, {})

        # METHOD 1: Standard n-gram
        try:
            standard_results = ch_corpus.match(frag_model, length_weighting=True)
            ranked = list(standard_results.items())
            gilg_rank_std = next((i+1 for i, (c, _) in enumerate(ranked) if "/L/1/4/" in c), 999)
            gilg_in_top5_std = sum(1 for c, _ in ranked[:5] if "/L/1/4/" in c)
            gilg_score_std = next((s for c, s in ranked if "/L/1/4/" in c), 0)
            top_score_std = ranked[0][1] if ranked else 0
        except Exception:
            continue

        # METHOD 2: TF-IDF weighted n-gram
        try:
            tfidf_results = ch_corpus.match_tf_idf(frag_model)
            tfidf_ranked = list(tfidf_results.items())
            gilg_rank_tfidf = next((i+1 for i, (c, _) in enumerate(tfidf_ranked) if "/L/1/4/" in c), 999)
            gilg_in_top5_tfidf = sum(1 for c, _ in tfidf_ranked[:5] if "/L/1/4/" in c)
            gilg_score_tfidf = next((s for c, s in tfidf_ranked if "/L/1/4/" in c), 0)
            top_score_tfidf = tfidf_ranked[0][1] if tfidf_ranked else 0
        except Exception:
            gilg_rank_tfidf = 999
            gilg_in_top5_tfidf = 0
            gilg_score_tfidf = 0
            top_score_tfidf = 0

        # METHOD 3: Distinctive vocabulary
        vocab_score, vocab_hits, vocab_details = score_distinctive_vocab(
            frag_model.signs if isinstance(frag_model.signs, str) else "",
            distinctive
        )

        # METHOD 4: Metadata (already loaded)


        meta_score, meta_reasons = score_metadata(frag_data)

        # Check for existing identification
        refs = frag_data.get("references", [])
        trad_refs = frag_data.get("traditionalReferences", [])
        notes = frag_data.get("notes", {})
        notes_text = notes.get("text", "") if isinstance(notes, dict) else ""
        all_ref_text = " ".join(
            [r.get("notes", "") + r.get("id", "") for r in refs] + trad_refs + [notes_text]
        ).lower()
        already_known = any(t in all_ref_text for t in ["gilgam", "bge", "george gilg"])
        ruled_out = "not gilgam" in all_ref_text or "nicht gilgam" in all_ref_text

        # ENSEMBLE SCORE
        # Normalize each method to 0-1 range
        s1 = 1.0 if gilg_rank_std == 1 else 0.7 if gilg_rank_std <= 3 else 0.3 if gilg_rank_std <= 10 else 0.0
        s1_dom = gilg_in_top5_std / 5  # 0.0 to 1.0

        s2 = 1.0 if gilg_rank_tfidf == 1 else 0.7 if gilg_rank_tfidf <= 3 else 0.3 if gilg_rank_tfidf <= 10 else 0.0
        s2_dom = gilg_in_top5_tfidf / 5

        s3 = min(vocab_score / 2.0, 1.0)  # Normalize vocab score

        s4 = meta_score

        # Weighted ensemble (require agreement across methods)
        ensemble = (
            0.25 * (s1 * 0.6 + s1_dom * 0.4) +  # Standard n-gram
            0.30 * (s2 * 0.6 + s2_dom * 0.4) +   # TF-IDF (higher weight — more discriminative)
            0.25 * s3 +                             # Distinctive vocabulary
            0.20 * s4                               # Metadata
        )

        # Agreement bonus: if ALL methods agree, boost confidence
        methods_agreeing = sum([
            gilg_rank_std <= 5,
            gilg_rank_tfidf <= 5,
            vocab_hits >= 3,
            meta_score >= 0.2,
        ])

        if methods_agreeing == 4:
            ensemble = min(ensemble * 1.15, 1.0)  # 15% boost for full agreement
        elif methods_agreeing <= 1:
            ensemble *= 0.7  # Penalty for single-method support

        # Confidence level
        if ensemble >= 0.65 and methods_agreeing >= 3:
            level = "VERY HIGH"
        elif ensemble >= 0.50 and methods_agreeing >= 2:
            level = "HIGH"
        elif ensemble >= 0.35:
            level = "MEDIUM"
        else:
            level = "LOW"

        results.append({
            "fragment_id": fid,
            "ensemble_score": round(ensemble, 3),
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
                "top_match": tfidf_ranked[0][0] if tfidf_ranked else "?",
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
            log.info("  %s [%s %.1f%%] %d/4 methods agree | std=#%d tfidf=#%d vocab=%d meta=%.2f",
                     fid, level, ensemble * 100, methods_agreeing,
                     gilg_rank_std, gilg_rank_tfidf, vocab_hits, meta_score)

    results.sort(key=lambda r: -r["ensemble_score"])

    # Summary
    very_high = [r for r in results if r["level"] == "VERY HIGH" and not r["already_known"] and not r["ruled_out"]]
    high = [r for r in results if r["level"] == "HIGH" and not r["already_known"] and not r["ruled_out"]]
    medium = [r for r in results if r["level"] == "MEDIUM" and not r["already_known"] and not r["ruled_out"]]
    known = [r for r in results if r["already_known"]]
    ruled = [r for r in results if r["ruled_out"]]

    log.info("ENSEMBLE RESULTS:")
    log.info("  VERY HIGH: %d | HIGH: %d | MEDIUM: %d", len(very_high), len(high), len(medium))
    log.info("  Already known: %d | Ruled out: %d", len(known), len(ruled))

    # Write report
    lines = []
    lines.append("=" * 72)
    lines.append("  ENSEMBLE CLASSIFICATION — MULTI-METHOD GILGAMESH IDENTIFICATION")
    lines.append(f"  Fragments scored: {len(results)}")
    lines.append(f"  Runtime: {time.time() - t_start:.0f}s")
    lines.append("=" * 72)
    lines.append("")
    lines.append("Methods combined:")
    lines.append("  M1: Standard n-gram overlap (length-weighted, all-corpus ranking)")
    lines.append("  M2: TF-IDF weighted n-gram (downweights common signs)")
    lines.append("  M3: Gilgamesh-distinctive vocabulary (signs overrepresented in Gilgamesh)")
    lines.append("  M4: Metadata (provenance, script, genre, description)")
    lines.append("")
    lines.append("Scoring: Weighted combination with agreement bonus.")
    lines.append("VERY HIGH = ensemble >= 65% AND 3+ methods agree")
    lines.append("HIGH = ensemble >= 50% AND 2+ methods agree")
    lines.append("")

    # Validation
    for r in results:
        if r["already_known"]:
            lines.append(f"VALIDATION: {r['fragment_id']} (known Gilgamesh)")
            lines.append(f"  Ensemble: {r['ensemble_score']:.0%} | Methods agreeing: {r['methods_agreeing']}/4")
            lines.append(f"  M1 std rank: #{r['m1_standard']['gilg_rank']} | M2 tfidf rank: #{r['m2_tfidf']['gilg_rank']}")
            lines.append(f"  M3 vocab hits: {r['m3_vocab']['hits']} | M4 meta: {r['m4_metadata']['score']:.2f}")
            lines.append("")

    for r in results:
        if r["ruled_out"]:
            lines.append(f"RULED OUT: {r['fragment_id']} (scholar noted 'not Gilgamesh')")
            lines.append(f"  Ensemble: {r['ensemble_score']:.0%} — FALSE POSITIVE EXAMPLE")
            lines.append("")

    # Results
    if very_high:
        lines.append("=" * 72)
        lines.append(f"  VERY HIGH CONFIDENCE — {len(very_high)} FRAGMENTS")
        lines.append("  3+ methods agree, ensemble score >= 65%")
        lines.append("=" * 72)
        lines.append("")

    for r in very_high + high:
        stars = "★★★" if r["level"] == "VERY HIGH" else "★★"
        lines.append(f"  {stars} {r['fragment_id']}   Ensemble: {r['ensemble_score']:.0%}   "
                     f"[{r['level']}] ({r['methods_agreeing']}/4 methods)")
        lines.append(f"    Description: {r['description']}")
        lines.append(f"    Collection: {r['collection']} | Best tablet match: {r['hunt_tablet']}")
        lines.append(f"    M1 Standard:  Gilg rank #{r['m1_standard']['gilg_rank']}, "
                     f"top-5: {r['m1_standard']['gilg_in_top5']}/5, "
                     f"score: {r['m1_standard']['gilg_score']:.3f}")
        lines.append(f"    M2 TF-IDF:    Gilg rank #{r['m2_tfidf']['gilg_rank']}, "
                     f"top-5: {r['m2_tfidf']['gilg_in_top5']}/5, "
                     f"score: {r['m2_tfidf']['gilg_score']:.3f}")
        tfidf_top = r['m2_tfidf']['top_match']
        is_gilg_tfidf = "/L/1/4/" in tfidf_top
        lines.append(f"    M2 #1 match:  {tfidf_top}{' ← GILGAMESH' if is_gilg_tfidf else ''}")
        lines.append(f"    M3 Vocabulary: {r['m3_vocab']['hits']} distinctive signs "
                     f"(score: {r['m3_vocab']['score']:.3f})")
        if r['m3_vocab']['top_signs']:
            signs_str = ", ".join(f"{s}({r:.1f}x)" for s, r in r['m3_vocab']['top_signs'][:5])
            lines.append(f"       Top signs: {signs_str}")
        lines.append(f"    M4 Metadata:  {r['m4_metadata']['score']:.2f}")
        for reason in r['m4_metadata']['reasons']:
            lines.append(f"       {reason}")
        if r['notes']:
            lines.append(f"    Notes: {r['notes']}")
        lines.append(f"    Link: https://www.ebl.lmu.de/library/{r['fragment_id']}")
        lines.append("")

    if medium:
        lines.append("-" * 72)
        lines.append(f"  MEDIUM CONFIDENCE — {len(medium)} fragments (not shown in detail)")
        lines.append("-" * 72)

    output_path = OUTPUT_DIR / "ensemble.md"
    output_path.write_text("\n".join(lines))

    json_path = FRAGMENTS_DIR / "ensemble.json"
    json_path.write_text(json.dumps(results, indent=2, ensure_ascii=False))

    log.info("Report: %s", output_path)
    log.info("Done in %.1fs", time.time() - t_start)

    print(f"\nVERY HIGH: {len(very_high)} | HIGH: {len(high)} | MEDIUM: {len(medium)}")
    print(f"Already known: {len(known)} | Ruled out: {len(ruled)}")
    print(f"Report: {output_path}")


if __name__ == "__main__":
    main()
