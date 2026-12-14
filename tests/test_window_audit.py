"""Check new-position eligibility without fitting or scoring models."""

import unittest
from collections import Counter
from unittest.mock import patch

from scripts import control_panel as cp, controls, ml_data as ml, passage_windows as pw
from scripts import window_audit as audit
from scripts.witnesses import Reading


class WindowAuditTest(unittest.TestCase):
    def test_all_three_positions_are_new_and_absent_from_the_reference(self):
        pairs, windows = audit.load()
        _, refs = controls.load_panel()
        prior = ml._read(pw.PANEL, pw.PANEL_HASH)
        used = {(r.tablet, r.line) for r in refs}
        for pair in prior["pairs"]:
            for item in pair["items"]:
                for row in (item, *item["sides"].values()):
                    used.add((item["chapter"], row["position"]))
        new = [(r["chapter"], r["position"] + d) for pair in pairs for r in pair for d in (-1, 0, 1)]
        self.assertEqual(len(set(new)), 180)
        self.assertTrue(used.isdisjoint(new))
        self.assertTrue(windows.keys().isdisjoint(pw.load()))
        self.assertEqual(Counter(y["chapter"] for x, y in pairs), {k: 5 for k in audit.WORKS})
        self.assertLessEqual(max(Counter(x["group"] for x, y in pairs).values()), 6)
        texts = set()
        for x, y in pairs:
            self.assertTrue(cp.held_out(x["group"]))
            self.assertEqual(cp.stratum(x), cp.stratum(y))
            for item in (x, y):
                self.assertTrue(item["editions"])
                sides = windows[controls.blind_id(item)]
                self.assertEqual(set(sides), {-1, 1})
                texts.add(tuple(item["tokens"]))
                for tokens in sides.values():
                    self.assertEqual(sum(map(bool, tokens)), 4)
                    self.assertTrue(tokens[0] and tokens[-1])
                    texts.add(tokens)
        self.assertEqual(len(texts), 180)

    def test_position_and_text_filters_include_the_entire_window(self):
        center = {"chapter": "I", "position": 2, "witness": "A"}
        index = {}
        for i, letters in enumerate(("abcde", "fghijk", "lmnop"), 1):
            number = dict(type="LineNumber", number=i, prefixModifier=None, suffixModifier=None, hasPrime=True)
            entry = {"manuscriptId": 1, "labels": ["i"], "line": {"lineNumber": number, "prefix": f"{i}'."}}
            index["I", i, "A"] = Reading("I", i, "A", "A", tuple(letters)), entry
        candidate = audit._candidate(center, index, set(), set())
        self.assertEqual(candidate.sides["sides"]["-1"]["tokens"], list("bcde"))
        self.assertEqual(candidate.sides["sides"]["1"]["tokens"], list("lmno"))
        for i in range(1, 4):
            self.assertIsNone(audit._candidate(center, index, {("I", i)}, set()))
        for text in ("abcde", "bcde", "fghijk", "lmnop", "lmno"):
            self.assertIsNone(audit._candidate(center, index, set(), {tuple(text)}))
        index["I", 1, "A"][1]["labels"] = ["ii"]
        self.assertIsNone(audit._candidate(center, index, set(), set()))

    def test_capacity_and_fingerprint_fail_closed(self):
        self.assertIsNone(audit._choose([], 0))
        with patch.object(audit, "PANEL_HASH", "0" * 64), self.assertRaisesRegex(ValueError, "SHA-256"):
            audit.load()
