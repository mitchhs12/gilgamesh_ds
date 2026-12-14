"""Synthetic cases for edition-row inference with known flank offsets."""

import unittest

from scripts.line_placement import Placement
from scripts.witnesses import Reading


def reading(line, *tokens, tablet="I", witness="A"):
    return Reading(tablet, line, witness, witness, tokens)


class PlacementTest(unittest.TestCase):
    def test_two_flanks_can_place_an_unindexed_center(self):
        probe = Placement([reading(1, "a"), reading(3, "b")], {"I": 3})
        result = probe.probe(("unseen",), {-1: ("a",), 1: ("b",)}, ("I", 2))
        self.assertEqual(result, {"center_rank": None, "flanks_rank": 1, "ordered_rank": 1,
                                  "reversed_rank": None, "supported": True, "indexed": False,
                                  "ordered_score": 0.666666666667, "reversed_score": 0.0})

    def test_alignment_scores_use_all_supplied_lines_and_ignore_target(self):
        probe = Placement([reading(1, "a"), reading(2, "b"), reading(3, "c")], {"I": 3})
        sides = {-1: ("a",), 1: ("c",)}
        for target in [("I", 2), ("I", 1), None]:
            result = probe.probe(("b",), sides, target)
            self.assertEqual(result["ordered_score"], 1.0)
            self.assertEqual(result["reversed_score"], 0.333333333333)
        result = probe.probe(("b",), {1: ("unseen",)}, None)
        self.assertEqual(result["ordered_score"], 0.5)
        self.assertEqual(result["reversed_score"], 0.5)

    def test_reversing_offsets_favors_the_opposite_location(self):
        refs = [reading(1, "a"), reading(2, "x"), reading(3, "b"),
                reading(4, "x"), reading(5, "a")]
        probe = Placement(refs, {"I": 5})
        sides = {-1: ("a",), 1: ("b",)}
        left = probe.probe(("x",), sides, ("I", 2))
        right = probe.probe(("x",), sides, ("I", 4))
        self.assertEqual(left["center_rank"], 2)
        self.assertEqual((left["ordered_rank"], left["reversed_rank"]), (1, 2))
        self.assertEqual((right["ordered_rank"], right["reversed_rank"]), (2, 1))
        self.assertIsNone(right["flanks_rank"])
        self.assertTrue(right["supported"])
        self.assertTrue(right["indexed"])

    def test_each_line_has_one_peak_vote_regardless_of_length_or_witness_count(self):
        refs = [reading(1, "a", "b", "c"), reading(1, "a", "b", "c", witness="B"),
                reading(3, "d")]
        probe = Placement(refs, {"I": 3})
        result = probe.probe(("a", "b", "c"), {1: ("d",)}, ("I", 2))
        self.assertEqual(result["flanks_rank"], 1)
        self.assertEqual(result["ordered_rank"], 2)
        self.assertIsNone(result["reversed_rank"])
        self.assertIsNone(result["center_rank"])

    def test_no_crossing_tablet_edges_or_counting_impossible_centers(self):
        refs = [reading(3, "x"), reading(1, "x", tablet="II")]
        probe = Placement(refs, {"I": 3, "II": 2})
        left = probe.probe((), {-1: ("x",)}, ("I", 2))
        self.assertEqual(left["reversed_rank"], 1)
        self.assertIsNone(left["ordered_rank"])
        self.assertFalse(left["supported"])
        right = probe.probe((), {-1: ("x",)}, ("II", 2))
        self.assertEqual(right["ordered_rank"], 1)
        self.assertIsNone(right["reversed_rank"])
        self.assertIsNone(probe.probe((), {-1: ("x",)}, ("II", 1))["ordered_rank"])

    def test_coverage_does_not_require_matching_query_tokens(self):
        probe = Placement([reading(1, "a"), reading(2, "b")], {"I": 3})
        result = probe.probe(("",), {-1: ("unknown",)}, ("I", 2))
        self.assertTrue(result["supported"] and result["indexed"])
        self.assertTrue(all(v is None for k, v in result.items() if k.endswith("_rank")))
        alone = probe.probe(("b",), {}, ("I", 2))
        self.assertFalse(alone["supported"])
        self.assertIsNone(alone["flanks_rank"])
        self.assertEqual(alone["ordered_rank"], 1)
        self.assertEqual(alone["reversed_rank"], 1)

    def test_empty_index_and_invalid_inputs(self):
        probe = Placement([], {"I": 3})
        result = probe.probe(("a",), {1: ("b",)}, ("I", 2))
        self.assertTrue(all(not v for v in result.values()))
        with self.assertRaises(ValueError):
            probe.probe(("a",), {0: ("a",)}, ("I", 2))
        with self.assertRaises(ValueError):
            Placement([reading(4, "a")], {"I": 3})
