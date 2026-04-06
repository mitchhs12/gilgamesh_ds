# Gilgamesh Project

Computational textual criticism of the Standard Babylonian *Epic of Gilgamesh* using the [Electronic Babylonian Literature (eBL) Fragmentarium](https://www.ebl.lmu.de/).

## What This Does

1. **Assembles a composite text** of the complete SB *Epic of Gilgamesh* (Tablets I–XII) from the eBL API, with a line-level preservation taxonomy based on quantified Leiden Convention bracket density.

2. **Searches 36,158 cuneiform fragments** for potential unidentified Gilgamesh manuscripts using an ensemble of four independent classification methods.

## Key Finding

The commonly cited "~95% recovered" figure for Gilgamesh includes substantial scholarly reconstruction. Our line-level analysis shows:

| Metric | Lines | Percent |
|--------|-------|---------|
| Directly attested (readable on clay) | 1,071 | **40%** |
| Total coverage (incl. reconstruction) | 2,545 | 95% |
| Full lacunae (no text at all) | 138 | 5% |

The 55% gap between 40% and 95% represents 1,474 lines of scholarly restoration — the primary opportunity zone for new fragment identifications.

## Classification Methods

The fragment search uses four independent methods in ensemble:

- **M1: Standard n-gram overlap** — length-weighted overlap coefficient against all 198 literary chapters in the eBL corpus
- **M2: TF-IDF weighted n-gram** — downweights common cuneiform signs, upweights rare ones
- **M3: Gilgamesh-distinctive vocabulary** — signs statistically overrepresented in Gilgamesh (log-likelihood ratio)
- **M4: Metadata scoring** — provenance, script type, genre, cataloguer's description

Only fragments where **3+ methods independently agree** are flagged as candidates.

## Project Structure

```
gilgamesh/
  scripts/
    fetch.py          # Pull all Gilgamesh data from eBL API
    assemble.py        # Parse and build composite text with preservation taxonomy
    hunt.py            # N-gram matching against 36k fragments
    classify.py        # All-corpus ranking (single method)
    ensemble.py        # 4-method ensemble classification
    align.py           # ABZ sign positional alignment (v1)
    align_v2.py        # ATF transliteration alignment (v2)
    gap_matcher.py     # Map gaps and match candidates to specific lacunae
    report.py          # Generate summary reports
  data/
    raw/               # Raw JSON from eBL API (39 chapters)
    cache/             # Cached corpus models (pickle)
    fragments/         # Fragment match results and classification data
  output/
    epic_of_gilgamesh.txt    # Composite text with preservation status per line
    final_report.md          # Full research report
    ensemble.md              # Ensemble classification results
    classification.md        # Single-method classification
    alignments_v2.md         # Positional alignment results
    gap_analysis.md          # Gap mapping
    fragment_candidates.md   # Raw hunt results
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests pandas tqdm
pip install git+https://github.com/ElectronicBabylonianLiterature/ngram-matcher
```

Requires Python 3.8+. No GPU needed — runs on a laptop.

## Usage

```bash
# Step 1: Fetch all Gilgamesh data from eBL (39 chapters, ~40 seconds)
python scripts/fetch.py

# Step 2: Assemble composite text with preservation taxonomy
python scripts/assemble.py

# Step 3: Hunt for candidate fragments (uses cached data after first run)
python scripts/hunt.py

# Step 4: Ensemble classification against full corpus
python scripts/ensemble.py
```

Logs are written to `*.log` files in the project root. Watch progress with:
```bash
tail -f ensemble.log
```

## Data Source

All data is sourced from the eBL Fragmentarium API (`https://www.ebl.lmu.de/api/`), which is publicly readable without authentication. The Gilgamesh corpus is at path `L/1/4`.

The eBL project is led by Prof. Dr. Enrique Jimenez at Ludwig-Maximilians-Universitat Munchen (LMU), funded by the Alexander von Humboldt Foundation.

## References

- George, A.R. (2003). *The Babylonian Gilgamesh Epic*. Oxford University Press.
- Simonjetz, F. et al. (2024). "Reconstruction of Cuneiform Literary Texts as Text Matching." *LREC-COLING 2024*.
- Worthington, M. (2012). *Principles of Akkadian Textual Criticism*. De Gruyter.
- Jimenez, E. et al. (2023). "Transliterated Cuneiform Tablets of the eBL Platform." *JOHD* 9(1).

## License

This project uses data from the eBL Fragmentarium and the open-source `ebl-ngram-matcher` (MIT license). The analysis code in `scripts/` is original work.
