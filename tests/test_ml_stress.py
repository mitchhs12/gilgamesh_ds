"""Eligibility and isolation checks for the exploratory reference-group sample."""

import unittest
from collections import Counter
from unittest.mock import patch

from scripts import control_panel as cp, controls, ml_data as ml, ml_stress as stress


class StressTest(unittest.TestCase):
    def test_matched_queries_are_distinct_and_require_group_holdout(self):
        panel = stress.load()
        primary, refs = controls.load_panel()
        train, extra, singles = ml.load()
        prior = [r for pair in primary + extra for r in pair]
        rows = [r for pair in panel for r in pair]
        texts = {tuple(r["tokens"]) for r in rows}
        locations = set(map(ml._position, rows))
        self.assertEqual(len(locations), len(rows))
        self.assertTrue(locations.isdisjoint(map(ml._position, prior)))
        self.assertEqual(len(texts), len(rows))
        self.assertTrue(texts.isdisjoint(tuple(r["tokens"]) for r in prior))
        self.assertTrue(texts.isdisjoint(r.tokens for r in train))
        self.assertTrue({r["group"] for r in rows}.isdisjoint(r.group for r in train))
        self.assertEqual(Counter(y["chapter"] for x, y in panel), {k: 9 for k in stress.WORKS})
        self.assertLessEqual(max(Counter(x["group"] for x, y in panel).values()), 6)
        self.assertTrue(locations.isdisjoint(stress._sb_links(dict(cp.positives()))))
        copies = Counter(r.tokens for r in refs)
        groups = {r.tokens: r.group for r in refs}
        for x, y in panel:
            tokens = tuple(x["tokens"])
            self.assertIn(ml._position(x), singles)
            self.assertFalse(cp.held_out(x["group"]))
            self.assertEqual(copies[tokens], 1)
            self.assertEqual(groups[tokens], x["group"])
            self.assertNotIn(tuple(y["tokens"]), copies)
            self.assertEqual(cp.stratum(x), cp.stratum(y))
            self.assertGreaterEqual(cp.stratum(x)[1], 6)
            self.assertTrue(x["editions"] and y["editions"])

    def test_reverse_parallel_exclusion_maps_printed_range_to_positions(self):
        def line(number, *links):
            return {"number": {"number": number}, "variants": [{"parallelLines": links}]}

        link = {"text": {"genre": "L", "category": 1, "index": 4}, "hasCf": True,
                "chapter": {"stage": "Standard Babylonian", "name": "VII "},
                "lineNumber": {"start": {"number": 22}, "end": {"number": 23}}}
        chapters = {"II": {"lines": [line(50, link)]}, "VII": {"lines": [line(21), line(22), line(23)]}}
        self.assertEqual(stress._sb_links(chapters), {("II", 1), ("VII", 2), ("VII", 3)})

    def test_incomplete_or_modified_input_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            stress._match([], [])
        with patch.object(stress, "PANEL_HASH", "0" * 64), self.assertRaisesRegex(ValueError, "SHA-256"):
            stress.load()
