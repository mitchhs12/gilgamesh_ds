"""Exercise the passage benchmark with small, synthetic witnesses."""

import json
import math
import unittest
from unittest.mock import patch

from scripts import benchmark as bm
from scripts.witnesses import Reading


def reading(line, text, group="A", tablet="I"):
    return Reading(tablet, line, f"{group}.{line}", group, tuple(text))


class BenchmarkTest(unittest.TestCase):
    def test_saved_readings_and_one_real_fold(self):
        rows = bm.load_readings()
        self.assertEqual(len(rows), 4615)
        self.assertEqual(len({(r.witness, r.tablet, r.line) for r in rows}), len(rows))
        self.assertEqual(len({r.group for r in rows}), 70)
        queries = [i for i, r in enumerate(rows) if sum(map(bool, r.tokens)) >= bm.MIN_TOKENS]
        self.assertEqual(len(queries), 2122)
        self.assertEqual({rows[i].tablet for i in queries}, set(bm.SB_TABLETS))
        q = next(r for r in rows if r.tablet == "I" and r.line == 6 and r.witness == "K.2756.C")
        index = bm.Index(rows, q.group)
        self.assertTrue(all(rows[i].group != q.group for docs in index.locations.values() for i in docs))
        scores = index.search(q.tokens)
        result = bm.rank_lines(rows, scores["bm25"], ("I", 6))
        self.assertEqual(result["rank"], 2)

    def test_display_text_cannot_end_the_data_element(self):
        unsafe = "</script><script>alert(1)</script>"
        with patch.object(bm, "process_tablet", return_value={"lines": [{"translation": unsafe}]}):
            page = bm.render_html([reading(1, "abcdef")], [])
        self.assertNotIn(unsafe, page)
        payload = page.split('id="payload">')[1].split("</script>")[0]
        self.assertEqual(json.loads(payload)["tablets"]["I"][0]["translation"], unsafe)

    def test_gaps_and_mask_break_adjacency(self):
        tokens = ("a", "", "b", "c", "d", "", "e", "f")
        masked = bm.mask_middle(tokens)
        self.assertEqual(masked, ("a", "", "b", "", "e", "f"))
        self.assertEqual(list(bm.terms(masked)), [("a",), ("b",), ("e",), ("f",), ("e", "f")])
        self.assertEqual(bm.mask_middle(tuple("abcdef")), ("a", "b", "", "e", "f"))

    def test_held_out_group_changes_neither_documents_nor_weights(self):
        refs = [reading(1, "aa"), reading(2, "a")]
        held = [reading(3, "aa", "B"), reading(4, "aaaaz", "B", "II")]
        index = bm.Index(refs + held, "B")
        self.assertEqual(set(index.locations), {("I", 1), ("I", 2)})
        scores = index.search(tuple("aaa"))
        self.assertEqual(scores, bm.Index(refs, "B").search(tuple("aa")))
        self.assertFalse(index.search(("z",))["bm25"])
        self.assertEqual(scores["overlap"], {0: 1, 1: 0.5})
        # Document 0 has three terms with multiplicity, against a mean of two.
        norm = 1.2 * (0.25 + 0.75 * 3 / 2)
        expected = (math.log(1.2) * 2.2 * 2 / (2 + norm)
                    + math.log(2) * 2.2 / (1 + norm))
        self.assertAlmostEqual(scores["bm25"][0], expected)

    def test_best_witness_per_position_and_last_tied_rank(self):
        rows = [reading(1, "a"), reading(1, "b", "B"), reading(1, "c", tablet="II"),
                reading(2, "d"), reading(3, "e")]
        scores = {0: 0.6, 1: 0.7, 2: 0.7 + 1e-13, 3: 0.8, 4: 0}
        result = bm.rank_lines(rows, scores, ("I", 1))
        self.assertEqual(result["answer"], (1, 0.7))
        self.assertEqual((result["first"], result["rank"]), (2, 3))
        self.assertEqual(result["top"], [(3, 0.8), (1, 0.7), (2, 0.7)])
        self.assertIsNone(bm.rank_lines(rows, scores, ("I", 3))["rank"])

    def test_absent_and_covered_but_disjoint_targets_both_count_as_misses(self):
        rows = [reading(1, "abcdef"), reading(2, "ghijkl"), reading(3, "mnopqr"),
                reading(1, "abcdef", "B"), reading(3, "z", "B"), reading(4, "g", "B")]
        trials = bm.evaluate(rows)
        self.assertEqual(trials, bm.evaluate(rows))
        for masked in (False, True):
            subset = [r for r in trials if r["masked"] == masked]
            self.assertEqual([(r["query"], r["covered"], r["exact"]) for r in subset],
                             [(0, True, True), (1, False, False), (2, True, False), (3, True, True)])
            for method in bm.METHODS:
                self.assertEqual([r[method]["rank"] for r in subset], [1, None, None, 1])
                self.assertEqual(bm.metrics(subset, method),
                                 {"n": 4, "hit1": 2, "hit10": 2, "hit20": 2, "mrr": 0.5})
        with self.assertRaises(ValueError):
            bm.evaluate([reading(1, ("a", "b", "", "c", "d", "e"))])

    def test_tie_credit_and_equal_group_weight_are_separate(self):
        rows = [reading(1, "a"), reading(2, "b"), reading(3, "c", "B")]
        trials = [{"query": i, "overlap": {"first": first, "rank": rank}}
                  for i, (first, rank) in enumerate([(1, 1), (10, 10), (9, 12)])]
        random_ties, equal_groups = bm.sensitivity(rows, trials, "overlap")
        self.assertAlmostEqual(random_ties, (1 + 1 + 2 / 4) / 3)
        self.assertEqual(equal_groups, 0.5)
        metrics = bm.metrics(trials, "overlap")
        self.assertEqual([metrics[k] for k in ("hit1", "hit10", "hit20")], [1, 2, 3])
        self.assertAlmostEqual(metrics["mrr"], (1 + 1 / 10 + 1 / 12) / 3)
