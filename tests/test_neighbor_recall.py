"""Synthetic sensitivity checks. The 916-case ranking is tested by test_rediscover."""

import unittest
from collections import Counter

from scripts import gap_search, neighbor_recall as nr
from scripts.rediscovery_data import Passage
from scripts.witnesses import Reading


def reading(i, tokens, name="ref"):
    return Reading("I", i, name, name, tuple(tokens))


def entry(i, labels=("ii",)):
    return {"manuscriptId": 1, "labels": labels,
            "line": {"lineNumber": {"type": "LineNumber", "number": i,
                                    "prefixModifier": None, "suffixModifier": None, "hasPrime": False}}}


class NeighborRecallTest(unittest.TestCase):
    def fixture(self, width=1):
        target = Passage("I", 2, "held", "held",
                         (tuple("abc"),) + (tuple("hid"),) * width + (tuple("def"),))
        index = {("I", i, "held"): (reading(i, "xyz", "held"), entry(i))
                 for i in range(1, width + 5)}
        refs = [reading(2, "abc"), reading(width + 3, "def")]
        return target, index, refs

    def evidence(self, target, index, refs):
        masked = gap_search.Reference(refs, {"I":9}).masked(gap_search.Gap("I",3,target.width))
        return nr._evidence(target, index, masked)

    def test_correct_offsets_for_both_widths(self):
        for width in (1, 2):
            target, index, refs = self.fixture(width)
            counts = self.evidence(target, index, refs + [reading(1,"xy"), reading(width+4,"yz")])
            self.assertEqual(counts["extra_text"], 2)
            self.assertEqual(counts["aligned_reference"], 2)
            self.assertEqual(counts["confirmed"], 2)
            # A match in the hidden interior or farther away cannot confirm.
            other = self.evidence(target, index, refs + [reading(3,"xyz"), reading(width+5,"xyz")])
            self.assertEqual(other, {"extra_text":2})

    def test_shared_pairs_on_any_boundary_witness_are_not_new(self):
        target, index, refs = self.fixture()
        for i in (1, 5):
            index["I", i, "held"] = reading(i, "bcq", "held"), entry(i)
        refs.extend([reading(2, "bc", "second"), reading(1, "bc"), reading(5, "bc")])
        refs[0] = reading(2, "ab")
        counts = self.evidence(target, index, refs)
        self.assertEqual(counts["any_shared_pair"], 2)
        self.assertEqual(counts["confirmed"], 0)
        counts = self.evidence(target, index, refs + [reading(5,"bcq")])
        self.assertEqual(counts["confirmed"], 1)

    def test_continuity_and_minimum_retained_tokens(self):
        target, index, refs = self.fixture()
        index["I", 1, "held"] = reading(1, "xyz", "held"), entry(1, ("iii",))
        index["I", 5, "held"] = reading(5, ["x", "", "y"], "held"), entry(5)
        self.assertFalse(self.evidence(target, index, refs))
        index["I", 5, "held"] = reading(5, "xyz", "held"), entry(7)
        self.assertFalse(self.evidence(target, index, refs))
        index["I", 5, "held"] = reading(5, "xyz", "held"), entry(5)
        counts = self.evidence(target, index, refs + [reading(5, ["x","","y","","z"])])
        self.assertEqual(counts["aligned_reference"], 1)
        self.assertEqual(counts["confirmed"], 0)

    def test_trial_denominator_and_outcome_integrity(self):
        counts = nr._summary(Counter(trials=7, original_true_flags=4, confirmed=3))
        self.assertEqual((counts["lost"], counts["fraction_retained"]), (1,0.75))
        self.assertIsNone(nr._summary(Counter())["fraction_retained"])
        with self.assertRaisesRegex(ValueError, "frozen"):
            nr._outcomes([])
