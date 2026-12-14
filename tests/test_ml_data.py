"""Check the offline training split and the secondary matched panel."""

import unittest
from collections import Counter
from unittest.mock import patch

from scripts import control_panel as cp, controls, ml_data as ml
from scripts.witnesses import Reading


class MLDataTest(unittest.TestCase):
    def test_frozen_sets_are_separate_and_matched(self):
        train, pairs, singles = ml.load()
        primary, refs = controls.load_panel()
        self.assertEqual(Counter(r.tablet for r in train), {"etana": 110, "ludlul": 119, "nippur": 142})
        self.assertEqual(len({r.tokens for r in train}), len(train))
        self.assertEqual(len({(r.tablet, r.line) for r in train}), len(train))
        self.assertTrue(all(sum(map(bool, r.tokens)) >= cp.MIN_TOKENS for r in train))
        self.assertEqual(Counter(y["chapter"] for x, y in pairs), {"ishtar": 16, "cuth": 16})
        self.assertLessEqual(max(Counter(x["group"] for x, y in pairs).values()), cp.GROUP_LIMIT)
        self.assertEqual(len(singles), 1038)
        self.assertEqual(sum(ml._position(x) in singles for x, _ in primary), 16)
        indexed = {(r.tablet, r.line) for r in refs}
        for x, y in pairs:
            self.assertTrue(cp.held_out(x["group"]))
            self.assertTrue(x["editions"] and y["editions"])
            self.assertIn(ml._position(x), singles)
            self.assertNotIn(ml._position(x), indexed)
            self.assertEqual(cp.stratum(x), cp.stratum(y))
        queries = [x for pair in primary + pairs for x in pair]
        texts = {tuple(x["tokens"]) for x in queries}
        self.assertEqual(len(texts), len(queries))
        self.assertEqual(len({ml._position(x) for x in queries}), len(queries))
        self.assertTrue(texts.isdisjoint(r.tokens for r in train))
        self.assertTrue({r.group for r in refs + train}.isdisjoint(x["group"] for x in queries))
        self.assertTrue({r.tokens for r in refs}.isdisjoint(tuple(x["tokens"]) for p in pairs for x in p))

    def test_training_selects_longest_then_witness_and_ignores_test_text(self):
        def row(i, name, tokens):
            return Reading("ludlul", i, name, name, tuple(tokens))

        rows = [row(1, "C", "abcdef"), row(1, "B", "aaaaaaa"), row(1, "A", "bbbbbbb"),
                row(2, "B", "bbbbbbb"), row(3, "D", "123456"), row(4, "E", "abbaab"),
                row(5, "F", ["a", "", "b", "b", "a", "b"])]
        for source in (rows, reversed(rows)):
            selected = ml._training(source, {("ludlul", 3)}, {tuple("abbaab")})
            self.assertEqual(list(selected), [rows[2]])

    def test_reverse_only_parallel_excludes_both_display_rows(self):
        def text(index):
            return {"genre": "L", "category": 1, "index": index}

        def chapter(index, number, parallels):
            return {"id": {"textId": text(index), "name": "I"},
                    "lines": [{"number": {"number": number}, "variants": [{"parallelLines": parallels}]}]}

        link = {"text": text(4), "chapter": {"stage": "Standard Babylonian", "name": "I"},
                "lineNumber": {"start": {"number": 23}, "end": {"number": 25}}, "hasCf": True}
        source = {"I": chapter(4, 24, []), "cuth": chapter(12, 9, [link])}
        self.assertEqual(ml._crossed(source), {("I", 1), ("cuth", 1)})

    def test_unverified_input_and_impossible_matching_fail_closed(self):
        with patch.object(ml, "PANEL_HASH", "0" * 64), self.assertRaisesRegex(ValueError, "SHA-256"):
            ml.load()
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            ml._match([], [], set())
