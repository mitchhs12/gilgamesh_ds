"""Synthetic continuity checks and integrity of the frozen context sample."""

import unittest
from collections import Counter
from unittest.mock import patch

from scripts import controls, passage_windows as pw
from scripts.witnesses import Reading


def entry(number, **changes):
    label = dict(type="LineNumber", number=number, hasPrime=True, prefixModifier=None, suffixModifier=None)
    label.update(changes)
    return {"manuscriptId": 1, "labels": ["o", "ii"], "line": {"lineNumber": label, "prefix": f"{number}'."}}


class PassageWindowTest(unittest.TestCase):
    def test_continuity_requires_same_section_and_unambiguous_numbers(self):
        self.assertTrue(pw._adjacent(entry(6), entry(5), -1))
        self.assertTrue(pw._adjacent(entry(6), entry(7), 1))
        for other in (entry(8), entry(7, hasPrime=False), entry(7, prefixModifier="a+"),
                      entry(7, suffixModifier="b"), entry(7, type="LineNumberRange"),
                      dict(entry(7), labels=["r", "ii"]), dict(entry(7), manuscriptId=2)):
            with self.subTest(other=other):
                self.assertFalse(pw._adjacent(entry(6), other, 1))
        self.assertFalse(pw._adjacent(dict(entry(6), labels=[]), dict(entry(7), labels=[]), 1))

    def test_nearest_readings_keep_internal_gaps_only(self):
        tokens = ("", "a", "", "b", "c", "", "d", "")
        self.assertEqual(pw._nearest(tokens, -1, 3), ["b", "c", "", "d"])
        self.assertEqual(pw._nearest(tokens, 1, 3), ["a", "", "b", "c"])

    def test_paired_direction_requires_both_sides_and_same_group(self):
        pair, index = [], {}
        for name, left, right in [("A", "abcd", "abcdef"), ("B", "xyz", "xy")]:
            pair.append(dict(id=name, witness=name, group=name, chapter="I", position=2, tokens=["z"]))
            for i, tokens in enumerate((left, "z", right), 1):
                index["I", i, name] = Reading("I", i, name, name, tuple(tokens)), entry(i)
        x, y = pw._window(pair, index)
        self.assertEqual([set(r["sides"]) for r in (x, y)], [{"-1"}, {"-1"}])
        self.assertEqual(x["sides"]["-1"]["tokens"], list("bcd"))
        self.assertEqual(y["sides"]["-1"]["tokens"], list("xyz"))
        index["I", 1, "A"] = Reading("I", 1, "A", "other", tuple("abcd")), entry(1)
        with self.assertRaisesRegex(ValueError, "group"):
            pw._window(pair, index)

    def test_frozen_pair_order_and_equal_token_budgets(self):
        data = pw.load()
        self.assertEqual(len(data), 300)
        for name, panel in pw._panels().items():
            counts = Counter()
            for pair in panel["pairs"]:
                x, y = [data[controls.blind_id(item)] for item in pair]
                self.assertEqual(x.keys(), y.keys())
                self.assertTrue(set(x) <= {-1, 1})
                counts[len(x)] += 1
                for side in x:
                    n = sum(map(bool, x[side]))
                    self.assertEqual(n, sum(map(bool, y[side])))
                    self.assertTrue(3 <= n <= 8)
                    for tokens in (x[side], y[side]):
                        self.assertTrue(tokens[0] and tokens[-1])
            self.assertEqual(tuple(counts[i] for i in range(3)),
                             {"primary": (10, 17, 37), "transfer": (12, 6, 14), "stress": (12, 14, 28)}[name])
        with patch.object(pw, "PANEL_HASH", "0" * 64), self.assertRaisesRegex(ValueError, "SHA-256"):
            pw.load()
