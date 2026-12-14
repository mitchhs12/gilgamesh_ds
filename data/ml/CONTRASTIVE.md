# Contrastive and adjacent-line study

## Choices fixed before inspecting predictions

The goal is to distinguish a reading assigned to Standard Babylonian Gilgamesh from a matched reading of another composition when the assigned position has no reading in the search index. The [previous study](README.md) supplies the panels, candidate features, group exclusions and labels. All three sets have already informed development. This is an exploratory comparison.

- Test single-line representations on the 42 original uncovered pairs, 32 transfer pairs and 54 additional manuscript holdouts. Keep the full 64 original pairs for the review-budget comparison. Refit the entire pipeline in each outer holdout fold.
- In the primary adjacent-line comparison, require a common side on both members, at least three readable units each, same witness, matching line labels and consecutive manuscript and edition positions. Use up to eight nearest retained units per side, clipped to equal lengths across the two members. If both sides qualify, include both. Compare with the same centers on the same pairs. Additional diagnostics require two sides, no corresponding reference at any supplied position or no reused context. Query labels never enter the models.
- Use a 32-dimensional unit-normalized linear projection of pooled training-only sign vectors. Fit a supervised contrastive objective. Each anchor favors other examples of its class outside its own manuscript group over examples of the other class. Use balanced batches of 64, temperature 0.2, 96 Adam steps of size 0.002 and seeds 17, 43 and 97. Average the three cosine margins against the training class centroids. Compare against those projections before learning, pooled ridge and the previous learned ranker. No selection by evaluation score.
- Give the center half the weight and split the other half among the available neighbors. Preserve single-line scores where no common neighboring line qualifies. Context availability requires knowledge of both matched cases, so this is a controlled comparison. The full-panel 17-slot test uses the same fallback and is diagnostic.
- Measure paired wins with half credit for ties. Compare contrastive multi-line scoring with its center alone and the strongest previous alternatives, including pooled ridge given the same additional text. Check consistency across panels, group-resampling ranges and effects of shared context before recommending a ranking change. Avoid a switch based on one point estimate.
- Test actual order separately. Align each query line by BM25 to retained reference readings and move its votes to candidate center positions by the signed offset. Reverse offsets as a control with exactly the same text. Report row retrieval separately from attribution. No surviving physical join or reconstruction follows from these scores.


## Reproduction

Run `python3 -B scripts/window_study.py --html output/window_explorer.html --csv output/window_scores.csv` from the repository with NumPy installed. The code trains the projection and previous models locally, prints the Markdown report and writes unblinded results. No test set is used to choose an epoch or hyperparameter.

The data come from the same [eBL chapter displays](README.md#sources) as the earlier ML comparison. No new external requests or independent readings were needed. The cleaned source readings remain credited to their editions. `windows.json` adds context to the 150 earlier pairs and links the input file hashes. The archive includes printed line labels and section information to audit adjacency. `window_audit.json` stores a later 30-pair sample. To check both archives against the nine local comparison displays, use the same directory layout as the earlier study and run the following commands.

```bash
python3 -B -S scripts/passage_windows.py DIRECTORY
python3 -B -S scripts/window_audit.py DIRECTORY
```

## Implementation details

The contrastive projection receives the earlier pooled, normalized positive-PMI sign representation learned only on the fold's own training texts. Minibatches contain 32 readings per class. The loss is the negative mean log softmax probability assigned to same-class partners. Both the denominator and the positive partners exclude the anchor's entire inferred manuscript group. Inference subtracts cosine similarity to the control centroid from similarity to the Gilgamesh centroid. The untrained comparison reuses exactly the same initial weights and training labels for its centroids. The model can exploit differences among the small number of training works. It receives no target row, catalogue features or test labels.

Display positions are one-based row indices within each saved chapter. Require the same manuscript ID, inferred group, museum identifier, nonempty section labels, prime and prefix, simple line numbers incrementing by one, and no suffix. This cannot settle uncertain section labels or physical adjacency. On the original three panels, choose each common side independently. Keep the nearest three to eight readable tokens using the shorter available length, preserving internal breaks. Both sides of a pair get the same amount of extra text per direction, though internal breaks may differ. The window may contain an adjacent row used by another test query. A separate sensitivity analysis drops pairs sharing a source row within a witness. A match on that row in a different reference witness remains admissible evidence. Manuscript groups are held out from all fitting for their test fold.

For placement, score each supplied line against every retained reference reading. Take the maximum per edition position and scale it by that query line's maximum across the index. Move each vote by minus its query offset, rejecting moves outside the tablet. Sum evidence even when the inferred center has no indexed witness. This tests agreement of offsets within the edition, potentially using different reference witnesses. The reverse control changes the signs of the offsets. The same model is not used to generate new text.

## Later disjoint audit

After inspecting the main results, freeze a check with three complete positions per case, four readable tokens from each immediate neighbor, no reference at any Gilgamesh position and no overlap with display positions or retained texts previously used for evaluation. Exclude cross-work parallels, repeated sequences and positions used in training. Select five matched pairs per control work, using the earlier exact period, central length and gap criteria. Favor work quotas with the least spare capacity, lower group reuse and common provenance. Limit positive groups to six cases. Try deterministic hash tie orders from zero and take the first feasible selection (38). Selection uses no scores. One hundred and eighty display positions are distinct, but the sample shares groups with earlier experiments. Only one pair draws both members from previously untested manuscript groups.

## Interpreting the exports

The CSV has one row per reading. Use both panel and pair number as the key. `uncovered` refers to the Gilgamesh center for both pair members. `supported` and position ranks are meaningful only for the Gilgamesh member. A blank rank indicates no positive vote at the target. `shared` marks reuse of a source row in any other window of the same witness. `before` and `after` are counts of retained tokens added from each direction. Suffix `_multi` means the center score was averaged with the mean of the available neighbor scores. An empty window falls back to the center alone. The normalized peak alignment scores for correct and reversed offsets are separate diagnostics. The explorer shows only pairs with matched context. The report also includes the full panels. Scores from separately fitted folds should be compared only within pairs.
