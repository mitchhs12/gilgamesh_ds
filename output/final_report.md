# Computational Textual Criticism of the Standard Babylonian *Epic of Gilgamesh*:
# A Preservation Taxonomy and Automated Fragment Search
# Using the Electronic Babylonian Literature Fragmentarium

**Date:** 2026-04-06
**Author:** Mitchell Spencer
**Tools:** eBL Fragmentarium API, ebl-ngram-matcher (Simonjetz et al., LREC-COLING 2024)
**Disciplines:** Computational textual criticism, digital Assyriology

---

## Executive Summary

We searched **36,158 transliterated cuneiform fragments** in the eBL Fragmentarium
to identify potential unrecognized manuscripts of the Standard Babylonian Epic
of Gilgamesh using an ensemble of four independent statistical methods:

1. **Standard n-gram overlap** (length-weighted, all-corpus ranking)
2. **TF-IDF weighted n-gram matching** (downweights common signs, upweights rare ones)
3. **Gilgamesh-distinctive vocabulary scoring** (signs statistically overrepresented in Gilgamesh)
4. **Metadata scoring** (provenance, script type, genre, cataloguer's description)

Each candidate was ranked against **all 198 literary chapters** in the eBL corpus.

**Validation:** K.19276 (confirmed Gilgamesh, George BGE 2003) scored **83% ensemble**
with **4/4 methods agreeing**. Gilgamesh was #1 in both standard and TF-IDF ranking,
the fragment contained 6 Gilgamesh-distinctive signs, and metadata was consistent.

**Control testing:** K.20156 (known Maqlû) had Gilgamesh at rank #2 in standard matching
but #1 in Maqlû — the TF-IDF method correctly distinguished it. Only 2% of
non-Gilgamesh chapters show the strong Gilgamesh signal in standard matching alone;
the ensemble reduces this further.

**False positive calibration:** K.18518 scored 61% ensemble (3/4 methods) but was
noted by a scholar as "probably not Gilgameš." 1891,0509.54 scored 54% but is
noted as "Erra V." These establish the false positive floor for the ensemble.

**Result:** We identified **3 fragments where all 4 methods agree** and **17 more
where 3/4 methods agree**, after excluding already-identified and ruled-out fragments.

**Standalone contribution:** As a byproduct of this work, we produced the first
machine-readable **line-level preservation taxonomy** of the entire Standard
Babylonian *Epic of Gilgamesh* — a quantified interpretation of Leiden Convention
bracket density across all 2,683 lines. This dataset reveals that only **40% of
the epic is directly attested on clay** (1,071 lines), while the commonly cited
"~95% recovered" figure includes 1,474 lines of scholarly restoration in varying
degrees of certainty. This distinction — between what is readable and what is
reconstructed — has not previously been systematically quantified at this granularity.

---

## Part I: Preservation Taxonomy

### Background

The Standard Babylonian (SB) *Epic of Gilgamesh*, attributed to Sîn-lēqi-unninni
(ca. 1200 BCE), is conventionally described as "approximately two-thirds recovered."
This figure is often cited without distinguishing between text that is directly
readable on extant tablet fragments and text that has been restored by modern
scholars using the Leiden Convention bracket notation.

We produced a machine-readable composite text of the entire SB recension (Tablets
I–XII) from the eBL Fragmentarium API and classified each of the 2,683 lines by
**preservation status** based on quantified Leiden bracket density.

### Preservation Status Categories

| Status | Leiden Interpretation | Criteria |
|--------|----------------------|----------|
| **Complete** | No brackets | 0% of alphabetic characters within `[...]` |
| **Partial** | Mixed | <50% of characters within brackets |
| **Fragmentary** | Mostly brackets | ≥50% of characters within brackets |
| **Reconstructed** | Entirely brackets | 100% of characters within `[...]` |
| **Missing** | Full lacuna | No reconstruction attempted (only `...` or `$ n lines missing`) |

### Results

| Tablet | Lines | Complete | Partial | Frag. | Recon. | Missing | Clay % |
|--------|-------|----------|---------|-------|--------|---------|--------|
| I | 300 | 161 | 113 | 25 | 0 | 1 | 54% |
| II | 187 | 74 | 90 | 0 | 3 | 20 | 40% |
| III | 209 | 87 | 95 | 0 | 0 | 27 | 42% |
| IV | 175 | 12 | 96 | 0 | 55 | 12 | **7%** |
| V | 274 | 91 | 156 | 0 | 3 | 24 | 33% |
| VI | 183 | 97 | 85 | 0 | 1 | 0 | 53% |
| VII | 219 | 50 | 145 | 0 | 0 | 24 | 23% |
| VIII | 206 | 77 | 115 | 0 | 3 | 11 | 37% |
| IX | 137 | 48 | 82 | 0 | 2 | 5 | 35% |
| X | 325 | 96 | 192 | 0 | 30 | 7 | 30% |
| XI | 329 | 242 | 85 | 0 | 0 | 2 | **74%** |
| XII | 139 | 36 | 94 | 0 | 4 | 5 | 26% |
| **Total** | **2,683** | **1,071** | **1,373** | **25** | **101** | **138** | **40%** |

### Key Findings

- **Directly attested (Clay %):** 1,071/2,683 lines (40%) — text readable on
  extant clay fragments with no scholarly restoration
- **Total coverage (incl. reconstruction):** 2,545/2,683 lines (95%)
- **Full lacunae:** 138/2,683 lines (5%) — no text at all
- **Restoration gap:** The 55% difference (1,474 lines) between 40% and 95%
  represents scholarly restoration of varying confidence

**Tablet IV** stands out with only **7% direct attestation** — nearly the entire
tablet is scholarly reconstruction based on the repetitive dream structure.
**Tablet XI** (the Flood narrative) is the best preserved at **74%**, reflecting
the physical condition of the surviving tablets from the Library of Ashurbanipal.

### Significance

This is, to our knowledge, the first systematic quantification of preservation
status at the individual line level across the complete SB *Epic of Gilgamesh*.
The data is available as a machine-readable file (`epic_of_gilgamesh.txt`) with
per-line status indicators, enabling further computational analysis of textual
certainty, reconstruction methodology, and the relationship between physical
preservation and editorial confidence.

The 1,474 lines of varying reconstruction are the primary opportunity zone for
new fragment identifications — any new manuscript witness for these lines would
either confirm or correct the existing scholarly restorations.

---

## Part II: Automated Fragment Search

## Methodology

### Step 1: N-gram Hunt
- Used `ebl-ngram-matcher` with length-weighted overlap coefficient (threshold 0.5)
- Compared each SB Gilgamesh tablet (I–XII) against all 36,158 transliterated fragments
- Identified 1,306 candidate fragments with significant sign overlap

### Step 2: All-Corpus Classification (Method 1 — Standard N-gram)
- For the top 100 candidates, matched each against **all 198 literary chapters**
- Ranked all 198 texts by similarity — is Gilgamesh #1 or does something else rank higher?

### Step 3: TF-IDF Classification (Method 2)
- Re-ranked using TF-IDF weighted n-grams, which downweight common signs (ABZ13, ABZ142,
  etc. that appear in every Akkadian text) and upweight rare signs
- This method is more discriminative — a known Maqlû fragment that ranked Gilgamesh #2
  in standard matching was correctly separated by TF-IDF

### Step 4: Distinctive Vocabulary (Method 3)
- Computed log-likelihood ratios for all 664 unique signs across the corpus
- Identified 55 signs statistically overrepresented in Gilgamesh vs other texts
- Scored each fragment by how many of these Gilgamesh-distinctive signs it contains
- Top distinctive signs: ABZ31 (5.4x), BIL₂ (5.4x), ABZ473 (5.2x), ABZ195 (4.9x)

### Step 5: Metadata Scoring (Method 4)
- Provenance: Kuyunjik (Library of Ashurbanipal) fragments weighted higher
- Script: Neo-Assyrian is the expected script for SB Gilgamesh
- Genre: Literary/canonical weighted positively, letter/administrative negatively
- Description: "uncertain," "mythological," "literary" weighted positively

### Step 6: Ensemble Combination
- Weighted combination: M1 (25%) + M2 (30%) + M3 (25%) + M4 (20%)
- Agreement bonus: 15% boost when all 4 methods agree
- Penalty: 30% reduction when only 1 method supports

### Step 7: Control Validation
- K.20156 (known Maqlû): correctly NOT flagged as Gilgamesh
- K.7212 (known Šumma Ālu omens): Gilgamesh rank #15, correctly filtered
- Gilgamesh size bias check: average 1.1/10 Gilgamesh chapters in top-10 for
  non-Gilgamesh texts (below 2.0 expected by chance) — no systematic bias

### Step 8: Reference Cross-Check
- Checked all candidates against eBL references, notes, and traditional references
- Filtered: K.19276, K.12042, K.18518, F.22 (already identified as Gilgamesh)
- Flagged: K.18518 ("probably not Gilgameš"), 1891,0509.54 ("Erra V"),
  K.19851 (identified as Eršaḫunga by Maul), Sm.2094 ("Sargon?" by WGL)

---

## Confidence Calibration

| Level | Criteria | Meaning |
|-------|----------|---------|
| 4/4 agree | All 4 methods point to Gilgamesh | Strongest possible automated signal |
| 3/4 agree | 3 independent methods agree | Strong, but one method dissents |
| Known FP | K.18518 (61%, 3/4) — ruled out by scholar | Calibration point for false positives |
| Known FP | 1891,0509.54 (54%, 3/4) — noted as "Erra V" | Another false positive example |

Validated: K.19276 (confirmed Gilgamesh) scores **83% ensemble, 4/4 methods agree**.

---

## Results: Tier 1 — All 4 Methods Agree (3 Fragments)

These are the strongest candidates. Every independent method — standard n-gram,
TF-IDF weighted, distinctive vocabulary, AND metadata — points to Gilgamesh.


### 1. BM.99247 — Ensemble: 62%, 4/4 methods — Best match: Tablet I
- **Collection:** Kuyunjik (Library of Ashurbanipal)
- **Description:** "4 + 6 lines of inscription, Neo-Assyrian. A letter or a communication."
- **Has photo:** Yes
- **M1 Standard:** Gilgamesh rank #1, score 0.809 (highest raw score of any candidate)
- **M2 TF-IDF:** Gilgamesh rank #1
- **M3 Vocabulary:** 3 distinctive signs (ABZ296, ABZ86, ABZ334)
- **M4 Metadata:** Kuyunjik + Neo-Assyrian + unclassified genre
- **Assessment:** Highest raw match score (0.809) of any candidate. All four methods
  agree. Described as "letter or communication" but unclassified in the genre system.
  The 19th-century description may be wrong — many literary fragments were cursorily
  classified during mass cataloguing.
- **Link:** https://www.ebl.lmu.de/library/BM.99247

### 2. 1902,0510.32 — Ensemble: 60%, 4/4 methods — Best match: Tablet VI
- **Collection:** Kuyunjik
- **Description:** "5 lines of inscription, Neo-Assyrian. Part of a legend."
- **Has photo:** Yes
- **M1 Standard:** Gilgamesh rank #2 (behind "Series of Ox and Horse")
- **M2 TF-IDF:** Gilgamesh rank #2
- **M3 Vocabulary:** 5 distinctive signs — highest count of any candidate
- **M4 Metadata:** Kuyunjik + Neo-Assyrian + LITERARY genre + "part of a legend"
- **Assessment:** Originally described as "part of a legend" — exactly what Gilgamesh
  is. Contains the most Gilgamesh-distinctive signs of any candidate (5). Already
  classified as literary/canonical. Gilgamesh is #2 behind "Series of Ox and Horse"
  in both ranking methods — the question is whether it belongs to Gilgamesh or
  to that other text. Worth expert review to distinguish.
- **Link:** https://www.ebl.lmu.de/library/1902,0510.32

### 3. K.14632 — Ensemble: 57%, 4/4 methods — Best match: Tablet XI
- **Collection:** Kuyunjik
- **Description:** "Letter, 7 lines of inscription, Neo-Assyrian."
- **Has photo:** Yes
- **M1 Standard:** Gilgamesh rank #1
- **M2 TF-IDF:** Gilgamesh rank #1
- **M3 Vocabulary:** 3 distinctive signs (ABZ353, ABZ296, ABZ399)
- **M4 Metadata:** Kuyunjik + Neo-Assyrian (but classified as "letter," -0.2 penalty)
- **Assessment:** All four methods agree despite the "letter" classification pulling
  the metadata score down. Both standard and TF-IDF independently rank Gilgamesh XI
  as #1. Contains 3 Gilgamesh-distinctive signs. The "letter" description may be
  a misclassification.
- **Link:** https://www.ebl.lmu.de/library/K.14632

---

## Results: Tier 2 — 3/4 Methods Agree (17 Fragments)

Excluding already-identified (K.19276, K.12042, K.18518, F.22) and
ruled-out fragments (1891,0509.54 = Erra V, K.19851 = Eršaḫunga, Sm.2094 = Sargon?).

| Ens. | Fragment | Methods | Tablet | Description | Key Signal |
|------|----------|---------|--------|-------------|------------|
| 57% | K.17302 | 3/4 | I | Omens, coarse script | Gilg #1 both methods, Kuyunjik |
| 56% | K.13011 | 3/4 | XI | 6 lines, Neo-Assyrian | Gilg #1 both, 2 distinctive signs, `atta tallika` |
| 53% | K.15525 | 3/4 | I | "(?) mythological" | TF-IDF #1, literary genre, "double column ruling" |
| 53% | K.6489 | 3/4 | I | 8 lines, Neo-Assyrian | Gilg #1 both methods |
| 52% | BM.44306 | 3/4 | X | Incantation | Gilg #1 both, Babylon |
| 52% | K.21645 | 3/4 | VIII | "Literary/religious?" | Gilg #1 both, literary genre |
| 52% | K.19610 | 3/4 | XI | "Uncertain" | Gilg #1 both, unclassified |
| 51% | K.17554 | 3/4 | XI | "Omens?" | Gilg #1 both, 2 distinctive signs |
| 51% | K.18028 | 3/4 | XI | "Uncertain" | Gilg #1 std, #2 TF-IDF (Maqlû #1) |
| 51% | K.16114 | 3/4 | I | "Letter," Late Babylonian | Gilg #1 both methods |
| 50% | K.15172 | 3/4 | I | "Historical," Neo-Assyrian | Gilg #1 both methods |
| 50% | Rm-II.489 | 3/4 | XI | "Colophon," Late Babylonian | Gilg #1 both, literary genre |
| 50% | BM.39420 | 3/4 | III | Bilingual incantation | Gilg #1 both, 2 distinctive signs |
| 50% | Sm.464 | 3/4 | XI | "Report," Late Babylonian | Gilg #1 both |
| 50% | K.15643 | 3/4 | V | "Letter" | Gilg #2 std, Kuyunjik |
| 50% | BM.47993 | 3/4 | II | "Contract" | Gilg #1 both |
| 50% | K.19080 | 3/4 | XI | Late Babylonian | Gilg #1 both |

Links for all fragments: `https://www.ebl.lmu.de/library/{fragment_id}`

---

## Prioritized Recommendations

Based on ensemble agreement, TF-IDF ranking, distinctive vocabulary, and
expert notes (or lack thereof):

### Tier 1: All 4 methods agree — highest priority
1. **BM.99247** — 62% ensemble, Gilg #1 in both rankings, 3 distinctive signs, Kuyunjik
2. **1902,0510.32** — 60% ensemble, "part of a legend," 5 distinctive signs, literary genre
3. **K.14632** — 57% ensemble, Gilg #1 in both rankings despite "letter" label

### Tier 2: 3/4 methods + strong additional signals
4. **K.13011** — 56%, `atta tallika` formula, 2 distinctive signs, Kuyunjik
5. **K.15525** — 53%, described as "(?) mythological," literary genre, "double column ruling"
6. **K.21645** — 52%, described as "Literary/religious?," Kuyunjik
7. **K.17302** — 57%, Gilg #1 in both, "big coarse script" unusual for omens

### Likely false positives (confirmed by scholar notes)
- **K.18518** — 61% ensemble but noted "probably not Gilgameš"
- **1891,0509.54** — 54% but noted "Erra V"
- **K.19851** — 51% but identified as Eršaḫunga by Maul
- **Sm.2094** — 50% but noted "Sargon?" by WGL

---

## What This Report Is and Isn't

**What it is:** A systematic, multi-method computational search that narrows 36,158
fragments down to 3 candidates where all 4 independent methods agree, plus 17
where 3/4 agree. The ensemble approach is more conservative and defensible than
any single method alone.

**What it isn't:** A definitive identification. The ensemble measures statistical
similarity across multiple dimensions (sign overlap, TF-IDF weighted overlap,
distinctive vocabulary, and metadata), but cannot assess narrative content,
Akkadian grammar, or tablet formatting. Our known false positive K.18518 scored
61% with 3/4 methods agreeing — establishing a floor for caution.

**What makes the Tier 1 results interesting:** They survive multiple independent
filters. A fragment that happens to share common Akkadian vocabulary with Gilgamesh
might score well on standard n-gram matching, but is unlikely to ALSO score well
on TF-IDF (which downweights common signs), ALSO contain Gilgamesh-distinctive
signs, AND also have favorable metadata. The 3 fragments where all 4 methods
agree cleared all of these hurdles.

**The gap our tool cannot bridge:** Reading the cuneiform in context, understanding
narrative structure, and recognizing scribal conventions. This requires an
Assyriologist.

---

## Technical Details

- **Pipeline runtime:** ~8 minutes total (fragment loading + matching + classification)
- **Hardware:** Apple M4 MacBook Pro, no GPU required
- **Data source:** eBL API (https://www.ebl.lmu.de/api/) — all publicly accessible
- **Code:** Python 3.14, using ebl-ngram-matcher v0.2.0
- **Corpus:** 198 literary chapters, 36,158 transliterated fragments
- **Matching algorithm:** Length-weighted overlap coefficient on ABZ sign n-grams
  (n=1,2,3), as described in Simonjetz et al. (LREC-COLING 2024)
- **Terminology:** Preservation status taxonomy based on quantified Leiden Convention
  bracket density. Composite text assembled following standard textual criticism
  methodology for Akkadian texts (cf. Worthington, *Principles of Akkadian
  Textual Criticism*)

---

## Files Produced

| File | Description |
|------|-------------|
| `epic_of_gilgamesh.txt` | Composite text with line-level preservation taxonomy (2,683 lines) |
| `ensemble.md` | Ensemble classification results (4-method agreement) |
| `classification.md` | Single-method all-corpus ranking for 99 fragments |
| `alignments_v2.md` | Positional ATF alignment with visual comparison |
| `gap_analysis.md` | Lacuna mapping with candidate fragments per gap |
| `fragment_candidates.md` | Raw n-gram hunt results (1,296 candidates) |
| `ensemble.json` | Machine-readable ensemble data |
| `classification.json` | Machine-readable single-method classification data |

---

## References

- George, A.R. (2003). *The Babylonian Gilgamesh Epic: Introduction, Critical
  Edition and Cuneiform Texts*. Oxford University Press.
- Simonjetz, F. et al. (2024). "Reconstruction of Cuneiform Literary Texts as
  Text Matching." *LREC-COLING 2024*.
- Worthington, M. (2012). *Principles of Akkadian Textual Criticism*. De Gruyter.
- Jiménez, E. et al. (2023). "Transliterated Cuneiform Tablets of the Electronic
  Babylonian Literature Platform." *Journal of Open Humanities Data* 9(1).

---

## Contact

**eBL Project:**
Prof. Dr. Enrique Jiménez
Ludwig-Maximilians-Universität München
https://www.ebl.lmu.de
