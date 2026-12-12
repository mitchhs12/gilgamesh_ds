# Searching for the Epic of Gilgamesh

**Which fragments deserve a closer reading?** This Python project compares transliterated cuneiform fragments with the twelve Standard Babylonian tablets of the *Epic of Gilgamesh*. It uses shared sign sequences, distinctive vocabulary and catalogue evidence to rank possible matches for expert review.

[Read the results](output/final_report.md) · [Inspect the scores](output/ensemble.md) · [Compare line alignments](output/alignments_v2.md) · [Browse the composite text](epic_of_gilgamesh.txt)

## What the search found

The April 2026 snapshot screened **36,158 fragments** from [Electronic Babylonian Literature](https://www.ebl.lmu.de/). It produced **17 leads for closer reading**. A lead is a reason to examine the fragment. Establishing a manuscript identification requires independent scholarly review.

| Stage | Records | How the set changed |
| --- | ---: | --- |
| First pass | 1,306 | Deduplicated 5,594 matches across twelve tablets at an overlap threshold of 0.50. |
| Selection | 100 | Set aside 10 existing corpus links, required five shared n-grams and selected the top 100 by overlap count. |
| Reranking | 99 | Compared each available fragment with 198 chapters. One selected record has no saved score. |
| Automated screen | 20 | Required a score of at least 0.500, three supporting signals and no prior or negative reference flag. |
| Reading list | 17 | Separated three records with competing attributions for further review. |

**Why a high score can be misleading.** Both overlap methods ranked a Gilgamesh chapter first for [K.18518](https://www.ebl.lmu.de/library/K.18518). Three signals supported the match, giving it a score of 0.606. But its catalogue note argues against the identification. The reference check excludes it from the reading list. The [full report](output/final_report.md) preserves that decision alongside the candidates.

## Try the saved search offline

From a fresh checkout with Python 3.11 or later, these commands use only the standard library. No network requests, downloads or model caches are needed.

```bash
python3 scripts/explore.py
python3 scripts/explore.py --fragment K.18518
python3 scripts/explore.py --html output/explorer.html
```

Open `output/explorer.html` in a browser to search all 100 selected records, filter by review status and inspect the evidence behind each score. The [latest successful workflow](https://github.com/mitchhs12/gilgamesh_ds/actions/workflows/ci.yml) also provides the explorer as a downloadable artifact for signed-in GitHub users.

Check for report drift with the first command. The other two rebuild the text and reports from the committed data.

```bash
python3 scripts/report.py --check
python3 scripts/assemble.py
python3 scripts/report.py
```

These commands recount the lines and render the saved search. Repeating the original live search is a separate operation.

## Classification methods

An n-gram is a sequence of signs. The [first pass](scripts/hunt.py) compares each fragment against the twelve tablets, keeping its highest-scoring match. The [baseline](scripts/classify.py) and [four-signal ranker](scripts/ensemble.py) then compare the selected fragments to chapters outside the epic as well.

| Signal | Weight | What counts as support |
| --- | ---: | --- |
| Length-weighted n-gram overlap | 25% | A Gilgamesh chapter ranks in the top five. |
| TF-IDF overlap | 30% | A Gilgamesh chapter ranks in the top five after downweighting common sequences. |
| Distinctive vocabulary | 25% | At least three hits on signs overrepresented in the epic. |
| Catalogue metadata | 20% | A metadata score of at least 0.20 from provenance, script, description and genre. |

The [scoring code](scripts/retrieval.py) gives a 15% bonus for four signals and a 30% penalty for zero or one. Both overlap measures use the same source text, so they are correlated. The weights and thresholds are heuristics. A score of 0.606 is not a 60.6% probability.

The separate [preservation analysis](output/final_report.md#preservation-across-the-twelve-tablets) counts **2,683 lines** by the share of alphabetic characters inside editorial brackets. This describes the markup of the first reconstruction variant. It cannot establish how much of a physical tablet survives.

## Run a new search

The live pipeline reads [eBL](https://www.ebl.lmu.de/corpus/L/1/4) and uses the [eBL n-gram matcher](https://github.com/ElectronicBabylonianLiterature/ngram-matcher). The pinned environment was tested with Python 3.13. Install Git and use a separate checkout for a new study because these commands replace the saved analysis files.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python scripts/hunt.py
python scripts/classify.py
python scripts/ensemble.py
python scripts/report.py
```

The first run can make more than a thousand catalogue requests. The [corpus loader](scripts/corpus.py) caches JSON responses under `data/cache/` and rebuilds matcher objects locally. Individual scripts write logs under `logs/`. A fresh checkout needs no previous cache. Today's corpus and rankings can differ from the April snapshot.

- **Missing records.** The original classification run recorded HTTP 403 for IM.124479.G. No score is available for that ID. Ranking stops on retrieval errors by default. To proceed past an individual fragment returning HTTP 403 or 404, add `--skip-unavailable` to each ranking command. Skipped IDs are logged, and no lower-ranked fragment takes their place.
- **Text and alignment.** The saved chapter displays and alignments are separate inputs. `python scripts/fetch.py` fills missing chapter displays. `python scripts/assemble.py` rebuilds the reading copies. To refresh the optional positional analyses, use `scripts/align.py` and `scripts/align_v2.py` before generating the reports.
- **Provenance.** The [saved inputs](data/fragments/) include per-tablet matches, the deduplicated pool and component scores. The historical JSON field `new_discoveries` means that the initial search found no structured Gilgamesh link. The [field notes](output/discovery_report.md) describe the earlier alignment review.

## Tests

```bash
python -m unittest discover -s tests -v
```

The offline checks compare all twelve sets of matches with the deduplicated pool, recompute the saved scores within the published rounding precision, check the reading list and reference exclusions, and verify the generated reports. Installing the pinned dependencies also enables a synthetic end-to-end run with the real matcher and simulated eBL responses. No test contacts the live corpus.
