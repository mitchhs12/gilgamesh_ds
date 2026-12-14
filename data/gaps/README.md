# Rediscovering masked passages

## Protocol fixed before scoring

The experiment tests fragments that contain readable text **on both sides** of a missing passage. It cannot place an isolated piece from the unknown interior alone. The text in the middle is withheld from scoring, including any translation, proposed restoration and parallel attached to that position. No trained model or global word frequencies are used. Surviving repetitions elsewhere in the poem are genuine competitors.

### Sampling and masking

1. Use the saved twelve Standard Babylonian tablets. Retain unflagged readings and logograms from individual library manuscripts with the [existing extraction](../../scripts/witnesses.py). Respect breaks, uncertain signs, and disputed joins. Use the earlier cross-work stem quarantine.
2. Form consecutive three- and four-row passages with at least three retained units per row, the same manuscript and section labels and consecutive manuscript line numbers. Within each width and tablet take the earliest finishing passage that does not overlap a previous one, breaking equal-start ties by a stable hash. The width sets can overlap. They measure separate scenarios.
3. Balance five folds by the number of selected passages per inferred manuscript group. Keep each group in one fold across both widths. The entire fold stays out of the index. For each query additionally mask every reference reading at the missing one or two display positions, across all witnesses. An unindexed boundary counts as a failure in the overall denominator.
4. Give the matcher an anonymous fragment bridging the gap, 49 other passages from the same held-out Gilgamesh fold at other positions, and 50 passages from nine other works. Match impostors by nearest retained lengths and break counts of the two boundaries, never by lexical overlap or the hidden interior. The empty-gap control replaces the true answer by the next wrong Gilgamesh passage. The nine other works are used only as comparison items. No fragments from their editions enter the reference.

### Decisions

- A boundary score is the best weighted Dice similarity with any retained witness of that row. Features are distinct single tokens and adjacent pairs and triples weighted 1, 2 and 3. No term crosses a break. Both boundaries must contribute to the geometric mean. Reverse their order for a negative control. A whole-tablet baseline measures containment of the same terms anywhere on the target tablet outside the mask.
- Rank the 100 candidates at the gap. Independently locate the true fragment among **all** legal starts of that width on the twelve tablets using ordered flanks. Only positive scores count and ties receive the last tied rank. A joint top-ten hit requires both ranks to be at most ten.
- For a conservative review flag require the unique highest-scoring candidate, a shared adjacent pair on each boundary, and the same unique best location across all tablets. Apply this rule unchanged with the true answer removed. Report the resulting false flags separately. These thresholds are pilot choices. No score is a probability.
- Report each width separately, including misses, boundary support, reversed-order and whole-tablet comparisons and the exact location test. Larger gaps, editorial subdivisions of a physical line and cases lacking a readable boundary require separate interpretation. An editorial display row need not correspond to one physical manuscript line.


## Replay

From the repository root, use Python 3.11 or later. The benchmark and dossier use only the standard library. The original April reports remain separate from this experiment.

```bash
python3 -B -S scripts/gap_dossier.py --html output/gaps.html --csv output/gap_comparisons.csv
python3 -B -S scripts/gap_dossier.py --trials output/rediscovery.csv
```

The first command scores all usable alignments and exports one row per gap and fragment, including abstentions. The explorer also lets you select other continuous alignments. A best window can be outside the benchmark shape. Such windows can block an otherwise eligible review flag if they tie or beat it. The second command reruns both the answer-present and answer-absent tests, writes one row per trial, and prints the report. Ranks are one-based and blank if there was no positive score. The numbered display start is the first hidden row. For the incoming passage the first observed boundary is one row earlier. `indexed_interior_rows_before_mask` records how many positions would have had any reading outside the held-out fold before the query-specific mask. It is never used for scoring.

All controls meet the readability minimum. Their source preparation removes duplicate interiors to diversify the sample, favors less represented groups, and minimizes overlap. Every work contributes 40 controls of each width. Candidate matching minimizes the sum of the absolute differences in retained lengths and break counts separately by side. This approximation does not match physical preservation. Candidate and source IDs are used for grouping, sampling and audits only. A separate check clips every candidate and decoy boundary to the three readable tokens closest to the hidden interval, preserving the interruptions inside the kept text. This sensitivity check was added after seeing the short boundaries of the 17 leads. It uses the same candidate sets and reference.

The ranker computes weighted Dice on distinct terms of lengths one to three. If multiple readings at a reference row have equal similarity it prefers one with an adjacent matching pair and then the lowest witness identifier. A location's two anchors may come from different witnesses. A unique proposed placement is required both among candidates in the gap and among all positions for the candidate. This deliberately conservative rule is a screen for expert review. It does not verify that the proposed text in the middle is grammatical, continuous with the narrative, or physically compatible with a specific object.

## The April reading list

The 17 museum identifiers come from the [saved reading list](../../output/final_report.md). Their complete public [Electronic Babylonian Library](https://www.ebl.lmu.de/) records were read individually on 12 December 2026. The compact derivative in `leads.json` retains source URLs, checksums, brief catalogue fields and cleaned, numbered readings. It contains no images. Use the source record for current attribution, precise measurement units, original signs, joins and bibliography. The script period field can disagree with catalogue prose. Both are presented for inspection, without scoring either one. Consult [eBL's editorial information](https://www.ebl.lmu.de/about/library/) before redistribution.

The gap definition follows the April first reconstruction variant. Rows without alphabetic text are collected into consecutive runs. Inspect individual witnesses for signs that the display omits. Printed labels retain prefixes, primes, suffixes and ranges. Consecutive displayed rows can conceal unnumbered losses or subdivisions within one physical line. The real-fragment pilot uses all saved library witnesses as reference after checking for shared museum stems with the leads. The blinded benchmark additionally quarantines cross-work stems and withholds entire groups. Neither operation assumes that an unlabelled fragment is a new identification.

In the [Tablet XI edition](https://www.ebl.lmu.de/corpus/L/1/4/SB/XI), printed 286 is display row 287. The relevant [K.2252](https://www.ebl.lmu.de/library/K.2252) readings are vi 6a, 6b and 7a. The editor infers a division after the first verse. The note cites George 2003, p. 895, and points to XI 296. This proposed restoration contributes no tokens. The 12 December [chapter display](https://www.ebl.lmu.de/api/texts/L/1/4/chapters/Standard%20Babylonian/XI/display), SHA-256 `8965a77a47ae7a372ee38006c50510aefca9050a8272825464b4eb75635632cf`, agreed with the saved chapter on the three positions, labels and retained readings. The exploratory within-line split check is separate from the benchmark and cannot issue review flags.

## Audit the data

The controls come from the same nine eBL editions and local display filenames as the [earlier studies](../ml/README.md#sources). `controls.json` records the hashes of those inputs, the twelve Gilgamesh chapters and the blocked stems. The four original works are documented in the [control protocol](../controls/README.md). The source names, IDs and editor credits remain those of the respective eBL editions. No network access is necessary to rerun scoring. With the original display responses in a directory, the commands below also verify extraction. Lead response filenames follow `gap_<museum number>.json` as returned by the public eBL fragment endpoint. Changes to the live editions require a separately versioned study.

```bash
python3 -B -S scripts/rediscovery_data.py DIRECTORY
python3 -B -S scripts/gap_leads.py DIRECTORY
```
