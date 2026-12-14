# Expanded search of the public eBL corpus

## Replay the evidence

```bash
python3 -B -S scripts/survey.py --html output/survey.html --cases output/cases.csv --gaps output/gaps.csv
```

The offline report requires only the standard library. The dossiers, catalogue links, cleaned comparisons, input checksums and per-gap counts are frozen in `survey.json`. The review notes in `assessments.json` record judgments on these exact records. Changes to the frozen evidence fail verification. The dossiers disclose the work labels.

## Sources

The scholarly reference is [George’s eBL edition of the Poem of Gilgameš](https://www.ebl.lmu.de/corpus/L/1/4), the April displays and the project’s [gap protocol](../gaps/README.md). The current data and 38 selected eBL library records were accessed on 12 December 2026. Each selected record links directly to its edition. Credit for the readings and catalogue information belongs to the eBL editors and contributors. See [library credits and reuse terms](https://www.ebl.lmu.de/about/library/). No photographs were copied. This local analysis does not grant rights to republish the source material.

The three full inputs used here are listed below. Save each under its local filename in a separate working directory. These files are not bundled with the code. The live endpoints can change. Do not silently substitute newer responses into this study.

| Local name | Source | SHA-256 of decoded file bytes |
|---|---|---|
| `fragment_signs.json` | [eBL fragment signs](https://www.ebl.lmu.de/api/fragments/all-signs) | `26c285d2f1b06d25ece1873eae5a3e836672e8a61da8a274572068d2d87e3ae1` |
| `chapter_signs.json` | [eBL chapter signs](https://www.ebl.lmu.de/api/corpus/all-signs) | `7a6e31128ce5b9babb358e598462590129a69b6159efa9253f48e03b05de1852` |
| `archive_atf.json` | [Cobanoglu et al., 2023, Zenodo v2, fragments.json](https://zenodo.org/records/10018951) | `4e970d8713315ca9559fb9dfd79956d5b19b1debb9941c22f8bed0339745d753` |

The archive matches the published MD5 `71538e2d86c8ba6d47f499892bb3e5d3`. The [public full-transliteration feed](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/main/ebl/example.py) timed out twice on its first page. The 2023 archive is an independent second pass. The 22,784 shared identifiers cannot be counted twice. The current sign pass and the archival text pass answer different questions.

## Rebuild from local inputs

Use a shell variable `D` set to the working directory containing the three files above and the saved current records. Run from the project root, with NumPy 2.4.4 installed for reranking. No command below contacts eBL.

```bash
python3 -B -S scripts/corpus_scan.py signs "$D/fragment_signs.json" "$D/chapter_signs.json" "$D/scan_signs.json"
python3 -B -S scripts/corpus_scan.py atf "$D/archive_atf.json" "$D/chapter_signs.json" "$D/scan_archive.json"
python3 -B scripts/corpus_priority.py "$D"
python3 -B -S scripts/xi_probe.py "$D"
python3 -B scripts/survey.py --verify "$D" --matches output/survey_matches.csv
```

The priority pass writes its two detailed JSON files and `selection.json` in that directory. The extra XI check writes `xi_probe.json`. Full verification also reads `dossiers/<ID>.json` and `dossiers/<ID>.links.json`, the two responses for each selected ID from the public fragment and fragment/corpus endpoints. The hashes appear in that order under `hashes` in the frozen study. The source responses are retained separately from the research repository. The verifier compares the regenerated results and assessments with the frozen version. A new snapshot or selection requires new curation.

## Retrieval decisions

1. Exclude previously identified and uncertain Gilgamesh links from the saved search, published manuscript identifiers from the chapter export and matching museum stems. This deliberately conservative screen can set aside unrelated suffix siblings. It cannot capture every reference hidden in a note. Other-work catalogue matches are retained as counterevidence.
2. Align each library witness separately with its normalized sign stream. Check identities and row counts against the saved edition and omit colophon and unplaced material. Use unambiguous token-to-code correspondences verified against that same row. The sign concordance drops 46 of 26,682 retained token units, none on the immediate boundaries. A single written sign can expand to several normalized codes. Normalized signs can include editorial restorations. Raw positions are provisional offsets, never physical line numbers.
3. Use a separate conservative tokenizer on archived ATF. Stop runs at structural breaks and discontinuous numbering, keep unreadable numbered lines, and treat missing signs as barriers. Ignore unparsed and ambiguous signs. This approximates the structured extractor and can lose or split valid text. The parser reproduced the previous 17 public-record extracts, but on the 38 newly selected current records only 15 were identical including all line labels, breaks and units. The final verification uses the structured records, not parser output.
4. Search each gap at its own width. Require at least three nonempty units on each candidate row and an adjacent pair on both best-matching boundaries. The bigram index shortlists exactly this necessary condition. Weight distinct unigrams, bigrams and trigrams by length and take the geometric mean of the two best per-witness boundary scores. Search reversed offsets under the same constraints. Counts are windows, not independent observations. Reversing each window leaves multiple correlated matches and does not estimate a field false-positive rate.
5. Compare each forward normalized hit with continuous exported rows in 186 non-Gilgamesh chapters. Exclude streams without usable IDs or signs, the source stem, and unplaced and colophon tails. The 1,863 eligible streams give 40,563 rows. For the strongest two-sided match require both edges in one witness and the same number of intervening rows. The corpus is incomplete and the comparison may contain restorations. A rival score is a clue only.
6. Rerank the archive's 393 forward windows using the [previous learned ranker](../ml/README.md). The model uses transliteration tokens, so its margins cannot be computed on normalized codes. Apply the [context weighting](../ml/CONTRASTIVE.md), averaging the interior with the mean boundary margin. Exclude exact training rows and training museum stems from model scoring. Within each gap, combine boundary and model order with equal reciprocal rank contributions, each with denominator 60 plus the worst tied rank. This exploratory choice is uncalibrated. Archive and sign scores are kept separate.
7. Restrict the primary shortlist to widths one and two, as in the simulated rediscovery benchmark. For every available gap, take the leading sign window, the leading archived reading window and the leading ML fusion window when available. Ties use ID and offset for selection. The sign pass contributed 19 leaders, the archive 13 per ranking. Deduplication yields 36 cases. The split-line probe separately tries the missing text at the end of one physical line followed by an adjacent numbered line for XI 286. Its two leaders are for inspection only.
8. Verify all 38 records with the current structured readings, physical runs and current corpus links. Search the selected gap again across all retained runs of each selected object. The strongest eligible passage may differ from the window that initially triggered review. A location rank compares the passage to every legal display position across the twelve tablets. It does not rank against every possible surviving physical fragment. Check at most two other rows beyond each boundary and report additional shared pairs. Scripts, notes, dimensions, signs of joins and competing genre or edition evidence inform the desk review. A missed match or absent catalogue link cannot rule out an attribution. Ni.2869 is identified separately in [Zaia, 2025, discussion at note 67](https://shanazaia.com/wp-content/uploads/2025/04/zaia_humor_as_pedagogy-jnes-2025.pdf#page=9).

## Reading the exports

The cases CSV names the strongest retained window for each selected gap and fragment, with links and the decision. The gap CSV covers all 67 gaps, including zeros. The matches CSV contains all forward and reverse hits in both first passes. In the sign pass, before and after are exported row ordinals. In the text pass, they are labels. Empty model, competitor and position fields mean that a particular check was not run. Position rank was computed for all forward archive hits and the main sign leaders, competing passages for forward sign hits and ML for forward text hits only. The split probe stays separate from those counts.

This survey tests for a fragment spanning the edges of a gap. It cannot discover unrelated interior-only pieces. It is not an independent confirmation, a photographic join analysis or a complete search of current text-level readings.
