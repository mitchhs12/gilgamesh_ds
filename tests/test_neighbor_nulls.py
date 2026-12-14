"""Check the wrong passage's local context against the target's masked references."""

import unittest
from unittest.mock import Mock

from scripts.gap_search import Gap, Reference
from scripts.neighbor_nulls import _check_neighbors, run
from scripts.rediscovery_data import Passage
from scripts.witnesses import Reading


def fake(lines, start, chapter, witness):
    for i, text in enumerate(lines, start):
        row = Reading(chapter, i, witness, witness, tuple(text))
        entry = {"manuscriptId": 7, "labels": ["r"],
                 "line": {"lineNumber": {"number": i, "type": "LineNumber",
                                          "hasPrime": True, "prefixModifier": None,
                                          "suffixModifier": None}}}
        yield (chapter, i, witness), (row, entry)


class NeighborNullsTest(unittest.TestCase):
    def setUp(self):
        self.src = ("abc", "lmn", "uvw", "rst", "xyz", "abc")
        self.index = dict(fake(self.src, 90, "other", "B"))
        self.p = Passage("other", 91, "B", "B", tuple(map(tuple, self.src[1:-1])))

    def check(self, left="aaa", right="abc"):
        refs = [r for _, (r, _) in fake([left,"lmn","mask","mask","xyz",right], 1, "I", "A")]
        search = Reference(refs, {"I":6}).masked(Gap("I",3,2))
        return _check_neighbors(self.p, self.index, search)

    def test_wrong_source_offset_matches_both_sides_of_target(self):
        self.assertEqual(self.check()["confirmed"], 1)
        self.assertEqual(self.check("abc")["confirmed"], 2)
        self.assertEqual(self.check("abc", "aaa")["confirmed"], 1)
        self.assertEqual(self.check("aaa", "aaa")["confirmed"], 0)

    def test_repeat_and_section_boundary_are_excluded(self):
        self.index.update(fake(["lmn"], 90, "other", "B"))
        self.index["other", 95, "B"][1]["labels"] = ["o"]
        out = self.check("lmn", "abc")
        self.assertEqual(out["extra_text"], 1)
        self.assertEqual(out["any_shared_pair"], 1)
        self.assertEqual(out["confirmed"], 0)

    def test_mismatch_or_corrupt_csv_fails_closed(self):
        self.index.update(fake(["abc"], 91, "other", "B"))
        with self.assertRaisesRegex(ValueError, "boundary"):
            self.check()
        trials = Mock()
        trials.read_bytes.return_value = b"corrupt"
        with self.assertRaisesRegex(ValueError, "Changed rediscovery"):
            run(Mock(), trials)
