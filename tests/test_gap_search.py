"""Synthetic gap searches in both directions, with no corpus files or network."""

import unittest
from math import sqrt

from scripts.gap_search import Gap, Reference, dice, features, rank, reviewable
from scripts.witnesses import Reading


LEFT = ("a", "b")
RIGHT = ("r", "s")


def reading(line, tokens, tablet="I", witness="A"):
    return Reading(tablet, line, witness, witness, tokens)


class GapSearchTest(unittest.TestCase):
    def test_weighted_dice_counts_distinct_grams_and_stops_at_breaks(self):
        grams, weight = features(("a", "b", "c", "", "a", "b"))
        self.assertEqual(grams, {("a",), ("b",), ("c",), ("a", "b"), ("b", "c"),
                                 ("a", "b", "c")})
        self.assertEqual(weight, 10)
        self.assertEqual(features(("", "", "")), (frozenset(), 0))
        self.assertEqual(dice(features(LEFT), features(())), 0)
        self.assertEqual(dice(features(LEFT), features(("a", "", "b"))), 2 / 3)

    def test_geometric_score_uses_the_best_individual_witness_per_side(self):
        refs = [reading(1, ("a",)), reading(1, LEFT, witness="B"), reading(3, (*RIGHT, "t"))]
        search = Reference(refs, {"I": 3}).masked(Gap("I", 2, 1))
        match = search.match(LEFT, RIGHT)
        self.assertEqual((match.left.witness, match.right.witness), ("B", "A"))
        self.assertEqual(match.score, round(sqrt(4 / 7), 12))
        self.assertTrue(match.anchored)
        self.assertEqual(search.match(RIGHT, LEFT).score, 0)
        self.assertEqual(search.tablet_score(RIGHT, LEFT), 1)
        self.assertEqual(search.tablet_score(LEFT, RIGHT), 1)

    def test_equal_dice_uses_a_bigram_then_witness_id_independently_of_order(self):
        query = ("a", "b", "c", "d")
        # The four isolated unigrams and each matching two-sign sequence all
        # contribute four units of shared weight with four units of total weight.
        rows = [reading(1, ("d", "", "c", "", "b", "", "a"), witness="A"),
                reading(1, ("a", "b"), witness="C"), reading(1, ("c", "d"), witness="B"),
                reading(3, RIGHT)]
        for refs in (rows, rows[::-1]):
            search = Reference(refs, {"I": 3}).masked(Gap("I", 2, 1))
            match = search.match(query, RIGHT)
            self.assertEqual(match.left.score, 0.4)
            self.assertEqual(match.left.witness, "B")
            self.assertTrue(reviewable(search, query, RIGHT, match, 0))

    def test_blank_or_gap_only_witnesses_supply_no_boundary_evidence(self):
        rows = [reading(1, ()), reading(3, ("", ""))]
        for extra, expected in [([], 0), ([reading(3, RIGHT, witness="B")], 1)]:
            search = Reference(rows + extra, {"I": 3}).masked(Gap("I", 2, 1))
            self.assertEqual(search.support(), expected)
            self.assertFalse(search.available(("I", 1)))
            self.assertIsNone(search.placement(LEFT, RIGHT))

    def test_only_the_masked_tablet_loses_all_interior_witnesses(self):
        gap = Gap("I", 3, 2)
        self.assertEqual((gap.boundary(False), gap.boundary(True)), (("I", 2), ("I", 5)))
        self.assertTrue(gap.hides(("I", 4)))
        self.assertFalse(gap.hides(("II", 4)))
        rows = [reading(1, LEFT), reading(2, LEFT), reading(5, RIGHT), reading(6, RIGHT),
                reading(3, LEFT, "II"), reading(6, RIGHT, "II")]
        # Hidden 3 and 4 would also be boundaries of competing starts 4 and 2.
        hidden = [reading(3, LEFT), reading(4, RIGHT), reading(3, ("secret",), witness="B"),
                  reading(4, ("secret",), witness="C")]
        for interior in (hidden, [reading(3, ("other",))], []):
            search = Reference(rows + interior, {"I": 6, "II": 6}).masked(gap)
            self.assertFalse(search.available(("I", 3)))
            self.assertFalse(search.available(("I", 4)))
            self.assertTrue(search.available(("II", 3)))
            self.assertEqual(search.locations(LEFT, RIGHT), {("I", 3): 1, ("II", 4): 1})
            self.assertEqual(search.placement(LEFT, RIGHT), 2)
            self.assertEqual(search.match(LEFT, RIGHT).score, 1)
            self.assertEqual(search.tablet_score(LEFT, RIGHT), 1)
            self.assertEqual(search.tablet_score(("secret",), ("other",)), 0)
            self.assertEqual(search.tablet_score(("a",), ("secret",)), 0.5)
            self.assertFalse(search.locations(("secret",), RIGHT))

    def test_missing_boundary_or_empty_query_abstains(self):
        refs = [reading(1, LEFT), reading(3, RIGHT)]
        for rows, before, after in [(refs[:1], LEFT, RIGHT), (refs, (), RIGHT),
                                    (refs, LEFT, ("",)), (refs, ("unknown",), RIGHT)]:
            search = Reference(rows, {"I": 3}).masked(Gap("I", 2, 1))
            match = search.match(before, after)
            self.assertEqual(match.score, 0)
            self.assertFalse(match.anchored)
            self.assertFalse(search.locations(before, after))
            self.assertIsNone(search.placement(before, after))
            self.assertFalse(reviewable(search, before, after, match, 0))
        empty = Reference([], {"I": 3}).masked(Gap("I", 2, 1))
        self.assertEqual(empty.support(), 0)
        self.assertEqual(empty.tablet_score((), ("",)), 0)

    def test_review_requires_bigrams_and_a_unique_winner_in_both_directions(self):
        refs = [reading(1, LEFT), reading(3, RIGHT)]
        search = Reference(refs, {"I": 3}).masked(Gap("I", 2, 1))
        best = search.match(LEFT, RIGHT)
        weak = search.match(("a", "", "b"), RIGHT)
        self.assertGreater(weak.score, 0)
        self.assertFalse(weak.anchored)
        self.assertEqual(rank(best.score, [weak.score, best.score]), 1)
        self.assertEqual(rank(weak.score, [weak.score, best.score, weak.score]), 3)
        self.assertIsNone(rank(0, [0, 0]))
        self.assertTrue(reviewable(search, LEFT, RIGHT, best, weak.score))
        self.assertFalse(reviewable(search, LEFT, RIGHT, best, best.score))
        self.assertFalse(reviewable(search, ("a", "", "b"), RIGHT, weak, 0))

        duplicate = refs + [reading(1, LEFT, "II"), reading(3, RIGHT, "II")]
        tied = Reference(duplicate, {"I": 3, "II": 3}).masked(Gap("I", 2, 1))
        self.assertEqual(tied.placement(LEFT, RIGHT), 2)
        self.assertFalse(reviewable(tied, LEFT, RIGHT, tied.match(LEFT, RIGHT), 0))

    def test_edges_never_wrap_into_another_tablet_or_shorter_gap(self):
        rows = [reading(1, LEFT), reading(3, RIGHT), reading(4, LEFT),
                reading(2, RIGHT, "II"), reading(3, LEFT, "II")]
        index = Reference(rows, {"I": 4, "II": 3})
        first = index.masked(Gap("II", 1, 1))
        self.assertEqual(first.support(), 1)
        self.assertEqual(first.locations(LEFT, RIGHT), {("I", 2): 1})
        self.assertIsNone(first.placement(LEFT, RIGHT))
        last = index.masked(Gap("I", 4, 1))
        self.assertEqual(last.support(), 1)
        self.assertIsNone(last.placement(LEFT, RIGHT))
        self.assertEqual(index.masked(Gap("I", 2, 2)).locations(LEFT, RIGHT), {})
        for start, width in [(0, 1), (1, 0), (4, 2)]:
            with self.assertRaises(ValueError):
                index.masked(Gap("I", start, width))
        with self.assertRaises(ValueError):
            Reference([reading(0, LEFT)], {"I": 4})
