# Matched reading study

The target is the Standard Babylonian *Epic of Gilgamesh*. A case is one retained manuscript reading of a single display row. The unit differs from the whole fragments in the April discovery screen. The model never receives the work name, display position or catalogue text.

## Run with Python 3.11 or later

From the project root, these commands use the standard library and the saved data.

```bash
python3 -B -S scripts/controls.py
python3 -B -S scripts/controls.py --html output/blind_review.html --key output/research_key.csv
python3 -B -S scripts/controls.py --reviews first.json second.json
```

The last command expects two independently completed review exports. No human ratings are bundled. The panel, CSV and study report are **unblinded**. The HTML contains only the anonymous reading IDs, the token sequences and the study code. It has no external dependencies. The names of its output files are examples.

## Study design

1. The saved Gilgamesh manuscripts provide positives and the reference text. Four other narrative works supply controls. Source selection was purposeful, informed by works in the earlier search. The edition assignments predate the scoring comparison. They are independent of the rankers, though they come from the same editorial resource. This is an exploratory study.
2. Group possible manuscript relatives across tablets by museum stem and within chapters by provenance, period, type and siglum stem. Merge transitively. Quarantine groups whose museum stems occur in multiple works, including other record types. This removes the stems K.12000 and IM.95180 and related records. A shared stem alone does not establish a join.
3. Use a fixed hash partition of inferred Gilgamesh groups. SHA-256 of the UTF-8 string `gilgamesh-controls-v1/` followed by the group identifier, read as a big-endian integer, gives the split. Remainder 2 modulo 3 is held out. The other groups supply the entire reference index. The choice of partition considered availability of different periods and provenances before scoring. No query enters the reference, even for other queries. Earlier line placement work used this edition, so the positive corpus is familiar.
4. Retain library manuscripts with an edition reference in the record or an earlier siglum for queries. Omit K.7224, duplicate witness readings at the same position and query rows with an explicit parallel to a work in the other class, even if the link says “cf.”. A lack of such a link does not rule out a parallel. The index uses all retained reference readings including short readings. It has no minimum length beyond one retained token.
5. Use the same extraction on both classes. Read individual unflagged readings and logograms, excluding broken or uncertain parts, restorations and unsupported signs. An empty token splits runs. Query readings require at least six retained units. Match exactly on manuscript period, number of retained tokens and number of internal breaks. Breaks do not capture the extent of damage or missing ends.
6. Choose 16 pairs per work in round-robin order. Prefer less used inferred groups on each side. Within equally used positive groups, favor the same provenance. Resolve remaining ties by stable record hash. Cap Gilgamesh groups at four queries, never reuse a display position or an exact token sequence, and never consult model scores or reference coverage during selection. Anzû and Nergal have one contributing control group apiece. SU-1951.108 belongs to the same inferred family as April record SU-1951.18.A. No exact April scored identifier appears among the queries.
7. Score each query against the same reference using the [pilot rankers](../../scripts/benchmark.py). Each document is an individual witness reading. Take the maximum score anywhere. Use unique query unigrams and adjacent bigrams, with no pairs across breaks. Overlap is the fraction of terms shared. BM25 uses k1 = 1.2, b = 0.75 and reference-only term statistics. Round scores to 12 decimals and order ties by a separate hash of the blind ID.
8. The primary comparisons use the first 17 readings and matched wins with half credit for ties. Report overlap retrieval at 100 separately, then rerank the same shortlist. Removing one control group at a time, separating covered positions and excluding exact copies are exploratory sensitivity analyses. The panel overrepresents positives. Its rates cannot be transferred to the roughly 36,000-fragment search.

## Independent reading protocol

Use a separate copy of the blind HTML for each reviewer. Keep reviewers away from the key, the source panel, the results and each other's answers until both exports are frozen. The reading is a cleaned token sequence without translations, editorial completions or photographs. It can be insufficient for attribution. Record “Uncertain” in that case. A missing answer is distinct from an uncertain one.

Compare the two exports without overwriting either. Review disagreements and uncertain readings separately with an adjudicator using the keyed edition context, original witnesses and bibliographic evidence. Record any changed attribution, supporting citation and reason in a separate versioned decision log. Preserve unanswered and unresolved cases separately. Agreement is descriptive and cannot by itself establish a new identification.

## Provenance and rebuilding

The source is the [Electronic Babylonian Library corpus](https://www.ebl.lmu.de/corpus/). The saved Standard Babylonian [Gilgamesh tablets](https://www.ebl.lmu.de/corpus/L/1/4) were edited by Andrew R. George. Four additional public Standard Babylonian chapter displays were accessed on 12 December 2026.

| Local source name | Edition | Editor | Display endpoint |
|---|---|---|---|
| `creation.json` | [Poem of Creation VI](https://www.ebl.lmu.de/corpus/L/1/2/SB/VI) | Adrian C. Heinrich | [JSON](https://www.ebl.lmu.de/api/texts/L/1/2/chapters/Standard%20Babylonian/VI/display) |
| `erra.json` | [Erra and Išum I](https://www.ebl.lmu.de/corpus/L/1/5/SB/I) | Enrique Jiménez | [JSON](https://www.ebl.lmu.de/api/texts/L/1/5/chapters/Standard%20Babylonian/I/display) |
| `anzu.json` | [Anzû I](https://www.ebl.lmu.de/corpus/L/1/10/SB/I) | Adrian C. Heinrich | [JSON](https://www.ebl.lmu.de/api/texts/L/1/10/chapters/Standard%20Babylonian/I/display) |
| `nergal.json` | [Nergal and Ereškigal](https://www.ebl.lmu.de/corpus/L/1/6/SB/-) | Tonio D. N. Mitto | [JSON](https://www.ebl.lmu.de/api/texts/L/1/6/chapters/Standard%20Babylonian/-/display) |

The panel includes selected, cleaned readings and edition reference IDs. The source data and editorial contributions remain credited to the eBL editions above. No photographs or additional raw chapter files are included. This is a local research derivative. Review the applicable edition terms before redistribution.

The panel pins the 16 input hashes. Run `python3 -B -S scripts/control_panel.py DIRECTORY` to verify extraction against the four byte-identical additional displays under the names above. Live editions may change. Any mismatch stops reconstruction to prevent silent substitution. Normal scoring requires no downloads. The local key identifies each reading by work, witness and one-based display position, which may differ from the printed line number.
