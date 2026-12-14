# Learning to recognize readings with no reference at the assigned position

## Design fixed before scoring

The primary comparison reuses the 42 previously reported pairs whose Gilgamesh position was absent from the fixed reference index. This panel has informed the research question and is exploratory. The metric is the share of matched pairs on which the Gilgamesh reading scores higher, with ties worth half. The main candidate is one learned ranker. Compare with both overlap and BM25. Report the component models as ablations, without selecting a winner on the test sets.

Evaluate a second panel of unused positions with two additional negative works. Its queries can come from the same held-out Gilgamesh groups as the first panel. Its controls come from different works and the two panels share no query texts or positions. Treat this as a transfer check, not an independent replication across all manuscripts. Report both panels separately.

Two narrower questions concern positions with only one group supplying retained text in the full saved library extract, and positions that also have no explicit Standard Babylonian Gilgamesh parallel or exact copy in the reference. Absence from a digital resource cannot establish the physical absence of a copy. Do not use coverage status, catalogue information, target location, or pair membership to score a query.

Keep the 17-reading budget as a secondary metric. Rank both alternatives together across all pairs in each subset. Also show results on the original 128 readings and on their common overlap shortlist of 100, including first-stage losses. Restricting a ranking to known uncovered pairs uses labels after scoring and is a diagnostic only. Such a filter would be unavailable for unknown fragments.

Treat the result as promising only if the primary ranker beats both baselines on the original 42 and the new pairs, with no loss of hits at 17 on the original 128. Inspect sensitivity to dropping one comparison manuscript group at a time. Even a favorable result warrants more independent data before deployment. Do not tune against the reported comparisons.

## Models

- The [existing pilot](../controls/README.md) supplies two fixed overlap and BM25 baselines. Their index is identical to the original matched study.
- Character model. Fit a class-balanced logistic regression on length-normalized counts of 2–5 character substrings. Mark token boundaries and keep adjacent readings together. Omit features seen in fewer than two training examples. Preserve case, Unicode and subscripts. Never concatenate across gaps.
- Context model. Learn distributional vectors from neighboring signs up to two positions away using positive pointwise mutual information. Pool sign and local interaction features. Fit a class-balanced ridge classifier. These small local embeddings are learned from the training material without a pretrained language model.
- Ranker. Combine overlap, BM25 and both model scores with a regularized linear pairwise logistic model. Fit on out-of-fold comparisons between readings with the same retained length and number of internal gaps. Hold out a whole negative work and disjoint Gilgamesh groups in each fold. Remove other readings at validation positions before fitting either the index or the models. Neither score standardization nor coefficient learning uses the test queries.

These are attribution experiments at the level of cleaned readings. They cannot reconstruct missing words, certify unknown manuscripts or establish field precision.


## Offline replay

Run `python3 -B scripts/ml_study.py --html output/ml_explorer.html --csv output/ml_scores.csv` in the repository. The only external package used here is NumPy (tested with 2.4.4 from the pinned requirements). Each run fits the models from scratch. Both exports reveal labels. Keep them separate from blind review materials.

In the CSV, pair numbers are local to a panel. Each pair has two readings. The columns `uncovered`, `singleton` and `parallel` describe the assigned Gilgamesh position for the pair. The `exact` field applies to the individual row. Scores in different columns and folds have different scales. Larger scores favor Gilgamesh. Only compare readings scored by the same fit. The last two columns contain follow-up diagnostic models.

## Model fitting and reproducibility

The base training set uses the 2,463 indexed Gilgamesh readings for retrieval. For supervised fitting, choose the longest eligible reading per position, with deterministic tie breaking and token-sequence deduplication, leaving 912 training examples. Further training inputs comprise 371 library readings from three other works. Training labels come from the edited work, without requiring an additional edition citation on each individual training record. Matched evaluation examples require an edition reference as in the previous protocol.

Training excludes exact negative copies of the test texts, repeated negative sequences and known cross-class parallels for the additional works. The new panel also excludes exact reference copies, previous query texts and display positions, known links to the other class and shared museum stems. It matches manuscript period, retained length and break count. Sixteen pairs per work favor one-group readings, then spread use across groups, with at most four positives per group. All 32 selected positions have only one contributing group. They span nine positive groups already in the original study. These manuscript groupings are proxies for physical relationships.

Character count rows have unit Euclidean length. The classifier uses 100 accelerated gradient steps and an L2 coefficient of 1 divided by training size. For the context model, count undirected co-occurrences at distances one and two, weighted by reciprocal distance. Add half the unit-normalized positive PMI vector to each sign's identity vector and normalize again. Concatenate normalized sums of these vectors with normalized sums of distance-weighted elementwise products of neighboring vectors. Fit ridge regression with unit penalty and equal class weight. Unknown signs break runs.

Three inner folds each hold out a negative work and a size-balanced partition of positive groups. Train the combination on differences of standardized out-of-fold scores, comparing all length- and gap-matched rows within each fold. Each matched control gets equal total weight within its work and each work gets equal total weight. The pairwise logistic regression uses L2 coefficient 0.1. Refit base models on all eligible training examples, then score anonymous token sequences. The learned combination never sees the later diagnostic features.

## Additional analyses after the primary experiment

- **Manuscript holdouts.** The positive readings in `stress.json` come from groups that supplied the original reference. Every query group is removed in full in the outer fold in which it is scored. Each of three outer folds refits the entire workflow, including the three inner training folds. There are 54 distinct single-group positions and nine matched controls from each of six works. Exclude both endpoints of annotated SB Gilgamesh parallels by printed-number range, other exact reference copies and positions or texts reused from the earlier evaluations. The cap is six positives per group. This sample includes 18 positive and 14 negative groups. The controls reuse some earlier groups. Do not pool ranks across the three outer fits.
- **Context ablation.** Replace the full contextual representation by either normalized counts of individual signs or the pooled training vectors without within-reading interactions. Use the same training data and ridge settings. These diagnostic variants never enter the learned ranker.
- **Sensitivity.** For paired differences, resample positive and negative groups separately with replacement, multiply their multiplicities per pair, and calculate the weighted difference in win rate for each of 5,000 draws with seed 20261212. Discard empty draws. These exploratory ranges condition on the fitted scores.

## Sources

The [eBL corpus](https://www.ebl.lmu.de/corpus/) supplies the editions. The earlier four comparison displays and twelve Gilgamesh tablets are documented in the [control protocol](../controls/README.md). Five additional public displays were accessed on 12 December 2026. The two JSON files preserve cleaned readings and case identifiers for local research. The transliterations and editorial contributions remain credited to their respective editions. No photographs are included.

| File | Edition | Editor | Display |
|---|---|---|---|
| `ml_etana.json` | [Etana II](https://www.ebl.lmu.de/corpus/L/1/9/SB/II) | Zsombor J. Földi | [JSON](https://www.ebl.lmu.de/api/texts/L/1/9/chapters/Standard%20Babylonian/II/display) |
| `ml_ludlul.json` | [Righteous Sufferer I](https://www.ebl.lmu.de/corpus/L/2/2/SB/I) | Aino Hätinen | [JSON](https://www.ebl.lmu.de/api/texts/L/2/2/chapters/Standard%20Babylonian/I/display) |
| `ml_nippur.json` | [The Poor Man of Nippur](https://www.ebl.lmu.de/corpus/L/1/11/SB/-) | Adrian C. Heinrich | [JSON](https://www.ebl.lmu.de/api/texts/L/1/11/chapters/Standard%20Babylonian/-/display) |
| `ml_ishtar.json` | [Descent of Ištar](https://www.ebl.lmu.de/corpus/L/1/8/SB/-) | Albert Setälä | [JSON](https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display) |
| `ml_cuth.json` | [Cuthaean Legend](https://www.ebl.lmu.de/corpus/L/1/12/SB/-) | Tonio D. N. Mitto | [JSON](https://www.ebl.lmu.de/api/texts/L/1/12/chapters/Standard%20Babylonian/-/display) |

The offline experiment needs no raw downloads beyond the files already in the repository. To audit extraction separately, place all nine original comparison displays in one directory using the filenames above and in the control protocol. Run `python3 -B -S scripts/ml_data.py DIRECTORY` and `python3 -B -S scripts/ml_stress.py DIRECTORY`. The code checks SHA-256 hashes against the frozen study and fails on source drift.
