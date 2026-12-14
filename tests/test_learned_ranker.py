"""Synthetic checks for cross-fitting and combining the text rankers."""

import unittest
from collections import Counter
from dataclasses import replace
from importlib.util import find_spec
from unittest.mock import patch

from scripts.witnesses import Reading

if find_spec("numpy"):
    import numpy as np
    from scripts import learned_ranker as lr


def examples():
    refs = [Reading("I", i, f"P{i}", f"family{i // 2}", ("ša", "a", "na", "GIŠ", "ma", f"i{i}"))
            for i in range(12)]
    controls = [Reading(f"work{i // 3}", i, f"N{i}", f"control{i // 3}", ("du", "bu", "ra", "KI", "ti", f"u{i}"))
                for i in range(9)]
    return refs, controls


@unittest.skipUnless(find_spec("numpy"), "install NumPy for the learned ranker")
class LearnedRankerTest(unittest.TestCase):
    def test_character_runs_do_not_bridge_gaps(self):
        runs = ("a", "ba", "", "ša")
        grams = list(lr.substrings(runs))
        self.assertEqual(grams, list(lr.substrings(("a", "ba"))) + list(lr.substrings(("ša",))))
        self.assertEqual(grams, list(lr.substrings(("", "a", "ba", "", "", "ša", ""))))
        self.assertIn("a|ba", grams)
        self.assertNotIn("ba|ša", grams)
        self.assertEqual({len(g) for g in grams}, {2, 3, 4, 5})
        self.assertEqual(list(lr.substrings(())), [])

    def test_character_vocabulary_learning_and_unknowns(self):
        model = lr.CharacterModel([("ab", "az"), ("ab", "ax")], [("du", "di"), ("du", "da")])
        self.assertIn("ab", model.vocab)
        self.assertNotIn("az", model.vocab)
        queries = [("ab",), ("du",), ("Ω",), ()]
        scores = model.predict(queries)
        self.assertGreater(scores[0], 0)
        self.assertLess(scores[1], 0)
        np.testing.assert_array_equal(scores[2:], [0, 0])
        np.testing.assert_allclose(scores[::-1], model.predict(queries[::-1]))
        self.assertEqual(model.predict([]).shape, (0,))
        rare = lr.CharacterModel([("a",)], [("z",)])
        np.testing.assert_array_equal(rare.predict([("a",), ("z",)]), [0, 0])
        with self.assertRaises(ValueError):
            lr.CharacterModel([], [("z",)])

    def test_cross_fit_excludes_groups_positions_works_and_copies(self):
        refs, negatives = examples()
        # Different witness at the validation location, another location with
        # the same text, a short row from its group, and a cross-work copy.
        refs += [replace(refs[0], witness="Z", group="other", tokens=("other",) * 6),
                 replace(refs[0], line=80, group="copy"),
                 replace(refs[0], line=81, tokens=("short",))]
        negatives.append(replace(negatives[0], line=82, tokens=refs[2].tokens))
        expected = list(lr.representatives(refs))
        self.assertEqual(len(expected), 12)
        self.assertEqual(expected, list(lr.representatives(refs[::-1])))
        positives_seen, negatives_seen = [], []
        for train_pos, train_neg, pos, neg in lr.folds(refs, negatives):
            self.assertTrue(train_pos and train_neg and pos and neg)
            self.assertEqual(len({r.tablet for r in neg}), 1)
            self.assertTrue({r.tablet for r in train_neg}.isdisjoint(r.tablet for r in neg))
            self.assertTrue({lr.location(r) for r in train_pos}.isdisjoint(lr.location(r) for r in pos))
            train, validation = train_pos + train_neg, pos + neg
            self.assertTrue({r.group for r in train}.isdisjoint(r.group for r in validation))
            self.assertTrue({r.tokens for r in train}.isdisjoint(r.tokens for r in validation))
            positives_seen.extend(pos)
            negatives_seen.extend(neg)
        self.assertCountEqual(positives_seen, expected)
        self.assertCountEqual(negatives_seen, negatives)
        self.assertTrue(all(n == 2 for n in Counter(r.group for r in positives_seen).values()))

    def test_matching_conditions_and_equal_weights_per_matched_control(self):
        pos, neg = examples()
        pos, neg = pos[:3], neg[:3]
        pos[2] = replace(pos[2], tokens=("a", "", "b", "c", "d", "e", "f"))
        neg[1] = replace(neg[1], tokens=("a", "b", "", "c", "d", "e", "f"))
        neg[2] = replace(neg[2], tokens=("long",) * 7)
        x = np.arange(6, dtype=float)[:, None]
        differences, weights = lr.matched_differences(x, pos, neg)
        np.testing.assert_array_equal(differences, [[-3], [-2], [-2]])
        np.testing.assert_allclose(weights, [0.25, 0.25, 0.5])
        with self.assertRaises(ValueError):
            lr.matched_differences(x[:4], pos, [neg[2]])

    def test_pairwise_fit_prefers_positive_and_is_invariant_to_order(self):
        differences = np.array([[1., -1., 0.], [2., -1., 0.], [1., -2., 0.]])
        weights = np.array([0.1, 0.6, 0.3])
        coef = lr.fit_pairwise(differences, weights)
        self.assertTrue((differences.dot(coef) > 0).all())
        self.assertEqual(coef[2], 0)
        np.testing.assert_allclose(lr.fit_pairwise(differences[::-1], weights[::-1]), coef)
        np.testing.assert_allclose(lr.fit_pairwise(-differences, weights), -coef)

    def test_all_negative_works_receive_equal_total_weight(self):
        refs, neg = examples()
        # Each fold has four matching positive readings and 1, 2 or 3 controls.
        selected = neg[:1] + neg[3:5] + neg[6:]
        with patch.object(lr, "fit_pairwise", wraps=lr.fit_pairwise) as fit:
            lr.LearnedRanker(refs, selected)
        weights = fit.call_args.args[1]
        np.testing.assert_allclose([w.sum() for w in np.split(weights, [4, 12])], [1/3] * 3)

    def test_full_ranker_predicts_from_tokens_and_preserves_query_order(self):
        refs, neg = examples()
        model = lr.LearnedRanker(refs, neg)
        queries = [refs[0].tokens[:-1], neg[0].tokens[:-1], ("Ω",), ()]
        rows = model.predict(queries)
        self.assertEqual(model.predict([]), [])
        self.assertEqual(len(rows), len(queries))
        self.assertGreater(rows[0]["ranker"], rows[1]["ranker"])
        for row in rows:
            self.assertEqual(set(row), set(lr.METHODS))
            self.assertTrue(np.isfinite(list(row.values())).all())
        for row in rows[2:]:
            self.assertTrue(all(row[k] == 0 for k in lr.FEATURES))
        reverse = lr.LearnedRanker(refs[::-1], neg[::-1]).predict(queries[::-1])
        for method in lr.METHODS:
            np.testing.assert_allclose([r[method] for r in rows], [r[method] for r in reverse[::-1]],
                                       atol=1e-10)

    def test_inadequate_partitions_and_shared_groups_are_rejected(self):
        refs, neg = examples()
        with self.assertRaises(ValueError):
            list(lr.folds(refs, neg[:3]))
        with self.assertRaises(ValueError):
            list(lr.folds(refs[:2], neg))
        with self.assertRaises(ValueError):
            lr.LearnedRanker(refs, [replace(neg[0], group=refs[0].group), *neg[1:]])
        with self.assertRaises(ValueError):
            list(lr.folds(refs, [replace(neg[0], group=neg[-1].group), *neg[1:]]))
