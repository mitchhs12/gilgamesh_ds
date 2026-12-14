"""Row alignment and evidence isolation checks without downloading eBL records."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import sign_reference as sr


def sign(name, **changes):
    attrs = {"value": name, "cleanValue": name, "enclosureType": [], "erasure": "NONE"}
    return {**attrs, "nameParts": [{**attrs, "type": "ValueToken"}], "type": "Reading", **changes}


def word(*parts):
    return {"value": "-".join(p["value"] for p in parts), "type": "Word", "parts": list(parts)}


def manuscript(i):
    return {"id": i, "type": "Library", "museumNumber": {"prefix": "K", "number": str(i)},
            "provenance": "A", "period": "B", "siglumDisambiguator": str(i),
            "colophon": {"numberOfLines": 0}, "unplacedLines": {"numberOfLines": 0}}


def line(i, *parts):
    return {"variants": [{"manuscripts": [{"manuscriptId": i, "line": {
        "type": "TextLine" if parts else "EmptyLine", "content": list(parts)}}]}]}


class SignReferenceTest(unittest.TestCase):
    def test_order_is_per_manuscript_and_blank_sign_rows_are_not_compacted(self):
        one, two = manuscript(1), manuscript(2)
        one["colophon"]["numberOfLines"] = one["unplacedLines"]["numberOfLines"] = 1
        raw = {"manuscripts": [one, two], "lines": [
            line(1, word(sign("a"))), line(2, word(sign("du"))), line(1),
            line(1, word(sign("x", type="UnclearSign"))), line(1, word(sign("ni")))]}
        code = {"manuscripts": [two, one], "signs": ["B", "A\n\nC\nunplaced\ncolophon"]}
        pairs = list(sr._line_pairs("X", raw, code))
        self.assertEqual([(key, signs) for key, _, signs in pairs], [
            (("X", 2, "K.2"), ("B",)), (("X", 1, "K.1"), ("A",)),
            (("X", 4, "K.1"), ()), (("X", 5, "K.1"), ("C",))])

    def test_mismatched_identity_count_and_missing_manuscripts_fail_closed(self):
        m = manuscript(1)
        raw = {"manuscripts": [m], "lines": [line(1, word(sign("a")))]}
        for source in [
            {"manuscripts": [dict(m, museumNumber=manuscript(2)["museumNumber"])], "signs": ["A"]},
            {"manuscripts": [m], "signs": ["A\nB"]},
            {"manuscripts": [], "signs": []},
            {"manuscripts": [m], "signs": []},
        ]:
            with self.subTest(source=source), self.assertRaises(ValueError):
                list(sr._line_pairs("X", raw, source))

    def test_only_unique_multi_code_solutions_are_used(self):
        def equation(words, codes):
            return None, [word(*(sign(x) for x in words))], tuple(codes)

        known = sr._concordance([
            equation("ab", "AB"), equation("acb", "ACDB"), equation("ce", "CDEF"),
            equation("x", "S"), equation("x", "T"), equation("x", "S"),
            equation("an", "ABC"), equation("an", "AZZ"),
            equation("uv", "XYZ"), equation("ak", "XLB"),
        ])
        self.assertEqual(known, {"a": ("A",), "b": ("B",), "c": ("C", "D"), "e": ("E", "F")})

    def test_contiguous_runs_and_expansions_are_verified_against_the_actual_row(self):
        mapping = {"a": ("A",), "b": ("B", "C"), "v": ("X",), "w": ("A/B",)}
        codes = ("A", "X", "B", "C")
        self.assertEqual(sr._translate(("a", "", "b"), mapping, codes), ("A", "", "B", "C"))
        self.assertEqual(sr._translate(("a", "unknown", "b"), mapping, codes), ("A", "", "B", "C"))
        self.assertFalse(sr._translate(("a", "b"), mapping, codes))
        self.assertFalse(sr._translate(("b", "", "a"), mapping, codes))
        self.assertFalse(sr._translate(("b",), mapping, ("B", "X", "C")))
        self.assertFalse(sr._translate(("v",), mapping, codes))
        self.assertFalse(sr._translate(("w",), mapping, ("A/B",)))

    def test_load_never_emits_restorations_dividers_or_determinatives(self):
        m = manuscript(1)
        raw = {"manuscripts": [m], "lines": [
            line(1, word(sign("ma"), sign("ni", flags=["#"])),
                 sign(":", type="Divider"), word(sign("mu", enclosureType=["BROKEN_AWAY"])),
                 word(word_det(), sign("ki"))),
            line(1, word(sign("mu", value="m[u")))]}
        code = {"textId": {"genre": "L", "category": 1.0, "index": 4.0},
                "stage": "Standard Babylonian", "name": "III",
                "manuscripts": [m], "signs": ["A B D C E F\nC"]}
        with TemporaryDirectory() as tmp, patch.object(sr.control_panel, "positives",
                                                        return_value=[("III", raw)]):
            path = Path(tmp) / "chapter_signs.json"
            path.write_text(json.dumps([code]), encoding="utf-8")
            self.assertEqual(sr.load(path), [sr.witnesses.Reading("III", 1, "K.1", "K.1", ("A", "", "F"))])
            for payload in ([], [code, code]):
                path.write_text(json.dumps(payload), encoding="utf-8")
                with self.assertRaises(ValueError):
                    sr.load(path)


def word_det():
    return {"value": "{d}", "type": "Determinative", "parts": [sign("d")]}
