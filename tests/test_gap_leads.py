"""Offline checks for physical runs in the saved fragment readings."""

import json
import unittest
from unittest.mock import patch

from scripts import gap_leads as leads


def line(n, *signs, prime=True, suffix=None):
    return {"type": "TextLine", "prefix": str(n) + ("'" if prime else "") + ".",
            "lineNumber": {"type": "LineNumber", "number": n, "hasPrime": prime,
                           "prefixModifier": None, "suffixModifier": suffix},
            "content": [{"type": "Word", "parts": list(signs)}]}


def sign(value, **changes):
    base = {"value": value, "cleanValue": value, "enclosureType": [], "erasure": "NONE"}
    return {**base, "type": "Reading", "nameParts": [dict(base, type="ValueToken")], **changes}


class GapLeadsTest(unittest.TestCase):
    def test_empty_numbered_lines_preserve_offsets_but_annotations_do_not_add_text(self):
        rows = [line(1, sign("a"), sign("ša", flags=["#"]), sign("ti")),
                {"type": "ParallelFragment", "content": [sign("injected")]},
                line(2, sign("na", enclosureType=["BROKEN_AWAY"])), line(3, sign("i"))]
        self.assertEqual(leads.runs(rows), [[{"label": "1'", "tokens": ["a", "", "ti"]},
                                             {"label": "2'", "tokens": []},
                                             {"label": "3'", "tokens": ["i"]}]])

    def test_number_changes_and_uncertain_continuity_break_runs(self):
        rows = [line(1), line(2), line(4), line(4), line(5, prime=False), line(6, prime=False),
                line(7, prime=False, suffix="a"), line(8, prime=False),
                {"type": "TextLine", "prefix": "?.", "content": []}, line(9, prime=False)]
        self.assertEqual(list(map(len, leads.runs(rows))), [2, 1, 1, 2, 1, 1, 1, 1])

    def test_structure_ends_runs_and_surface_change_resets_column(self):
        for kind in ["RulingDollarLine", "StateDollarLine", "LooseDollarLine", "EmptyLine", "Unknown"]:
            with self.subTest(kind=kind):
                self.assertEqual(len(leads.runs([line(1), {"type": kind}, line(2)])), 2)
        rows = [{"type": "SurfaceAtLine", "displayValue": "obverse?"},
                {"type": "ColumnAtLine", "displayValue": "column 1"}, line(1),
                {"type": "ColumnAtLine", "displayValue": "column 2"}, line(2),
                {"type": "SurfaceAtLine", "displayValue": "reverse"}, line(3)]
        self.assertEqual([r[0]["label"] for r in leads.runs(rows)],
                         ["obverse? column 1 1'", "obverse? column 2 2'", "reverse 3'"])

    def test_identifiers_and_integrity_fail_closed(self):
        record = {"museumNumber": {"prefix": "K", "number": "123", "suffix": ""}}
        with self.assertRaises(ValueError):
            leads._record("K.124", record)
        with patch.object(leads, "LEADS_HASH", "incorrect"), self.assertRaises(ValueError):
            leads.load()

    def test_saved_snapshot_and_catalogue_separation(self):
        records = leads.load()
        ids = [r["id"] for r in records]
        self.assertEqual(ids, leads.lead_ids())
        self.assertEqual(len(set(ids)), 17)
        self.assertEqual(set(ids), set(json.loads(leads.LEADS.read_bytes())["source_sha256"]))
        by_id = {r["id"]: r for r in records}
        self.assertEqual(list(map(len, by_id["BM.39420"]["runs"])), [9, 3])
        self.assertEqual(list(map(len, by_id["K.18028"]["runs"])), [1] * 8)
        self.assertIn("(?)", by_id["BM.44306"]["genres"][0])
        self.assertEqual(by_id["BM.99247"]["dimensions"], "Width 2.85 · Length 3.17")
        runs = [run for r in records for run in r["runs"]]
        rows = [row for run in runs for row in run]
        self.assertEqual((len(runs), len(rows), sum(not r["tokens"] for r in rows)), (37, 142, 56))
        self.assertEqual(sum(bool(s) for r in rows for s in r["tokens"]), 210)
        for row in rows:
            self.assertEqual(set(row), {"label", "tokens"})
            self.assertTrue(all(not t or t.isalnum() for t in row["tokens"]))
