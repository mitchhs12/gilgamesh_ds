"""Offline passage eligibility and frozen decoy checks, without fitting a model."""

import unittest
from collections import Counter
from unittest.mock import patch

from scripts import rediscovery_data as rd
from scripts.witnesses import Reading


def synthetic():
    index = {}
    for i in range(5, 9):
        number = dict(type="LineNumber", number=i + 15, hasPrime=True,
                      prefixModifier=None, suffixModifier=None)
        entry = {"manuscriptId": 1, "labels": ["r"], "line": {"lineNumber": number}}
        row = Reading("I", i, "K.1", "K.1", ("a", "", "b", str(i)))
        index["I", i, "K.1"] = row, entry
    return index


class RediscoveryDataTest(unittest.TestCase):
    def test_start_position_and_interior_width(self):
        index = synthetic()
        rows = list(rd._passages(index))
        self.assertEqual([(r.start, r.width) for r in rows], [(5, 1), (5, 2), (6, 1)])
        self.assertEqual(rows[1].lines[1:-1], (("a", "", "b", "6"), ("a", "", "b", "7")))
        for i in (5, 6, 7, 8):
            surviving = list(rd._passages(index, {("I", i)}))
            self.assertTrue(all(i not in range(r.start, r.start + len(r.lines)) for r in surviving))

    def test_rejects_interrupted_numbering_and_short_readings(self):
        index = synthetic()
        key = "I", 6, "K.1"
        index[key][1]["line"]["lineNumber"]["number"] = 22
        self.assertFalse(list(rd._passages(index)))
        index = synthetic()
        index[key] = Reading("I", 6, "K.1", "K.1", ("a", "", "b")), index[key][1]
        self.assertFalse(list(rd._passages(index)))

    def test_stable_selection_spreads_groups_and_rejects_duplicate_centers(self):
        rows = [rd.Passage("other", i, group, group, (("a",), (text,), ("z",)))
                for i, group, text in [(1, "A", "x"), (4, "A", "y"), (6, "B", "w"), (8, "B", "w")]]
        chosen = list(rd._sample(rows))
        self.assertEqual(chosen, list(rd._sample(reversed(rows))))
        self.assertEqual({r.group for r in chosen[:2]}, {"A", "B"})
        self.assertEqual(len(chosen), 3)

    def test_frozen_support_and_independent_controls(self):
        positive, negative = rd.positives(), rd.controls()
        self.assertEqual(Counter(r.width for r in positive), {1: 1865, 2: 1555})
        works = {*rd.cp.SOURCES, *rd.ml.SOURCES}
        self.assertEqual(Counter((r.chapter, r.width) for r in negative),
                         {(t, w): 40 for t in works for w in (1, 2)})
        self.assertTrue({r.group for r in positive}.isdisjoint(r.group for r in negative))
        centers = {r.lines[1:-1] for r in negative}
        self.assertEqual(len(negative), len(centers))
        self.assertTrue(centers.isdisjoint(r.lines[1:-1] for r in positive))
        self.assertTrue(all(sum(map(bool, line)) >= 3 for r in positive + negative for line in r.lines))
        with patch.object(rd, "PANEL_HASH", "0" * 64), self.assertRaisesRegex(ValueError, "SHA-256"):
            rd.controls()
