"""Synthetic tests for the offline witness extract."""

import unittest
from unittest.mock import patch

from scripts import assemble, witnesses


def token(kind, value, **changes):
    return dict({"type": kind, "value": value, "cleanValue": value,
                 "erasure": "NONE", "enclosureType": []}, **changes)


def sign(value, kind="Reading", **changes):
    changes.setdefault("nameParts", [token("ValueToken", value)])
    return token(kind, value, **changes)


def manuscript(mid, number, stem="1", suffix="", kind="Library"):
    return {"id": mid, "museumNumber": {"prefix": "K", "number": number, "suffix": suffix},
            "type": kind, "provenance": "Nineveh", "period": "Neo-Assyrian",
            "siglumDisambiguator": stem}


def variant(*ids):
    return {"reconstruction": [sign("invented")], "manuscripts": [
        {"manuscriptId": mid, "line": {"content": [{"type": "Word", "parts": [sign("ma")]}]}}
        for mid in ids]}


def chapter(manuscripts, *lines):
    return {"manuscripts": manuscripts,
            "lines": [{"number": {"number": 42}, "variants": row} for row in lines]}


def extract(**chapters):
    with (patch.object(assemble, "SB_TABLETS", list(chapters)),
          patch.object(assemble, "load_chapter", side_effect=lambda stage, t: chapters[t])):
        return witnesses.load_readings()


class WitnessTest(unittest.TestCase):
    def test_nested_marks_flags_and_unknowns_break_runs(self):
        for damaged in (
            sign("ma", enclosureType=["BROKEN_AWAY"]),
            sign("ma", flags=["#"]), sign("ma", erasure="ERASED"),
            sign("ma", nameParts=[token("ValueToken", "m"), token("BrokenAway", "["),
                                  token("ValueToken", "a")]),
            sign("ma", nameParts=[token("ValueToken", "ma", enclosureType=["BROKEN_AWAY"])]),
            token("UnclearSign", "x"), token("UnknownNumberOfSigns", "..."),
            token("Determinative", "{d}"), token("Joiner", "."),
        ):
            with self.subTest(damaged=damaged):
                parts = [damaged, sign("i"), token("Joiner", "-"), sign("GIŠ", "Logogram"),
                         damaged, damaged, sign("ti"), damaged]
                self.assertEqual(witnesses._tokens([{"type": "Word", "parts": parts}]),
                                 ("i", "GIŠ", "", "ti"))

    def test_word_boundaries_and_explicit_breaks(self):
        word = {"type": "Word", "parts": [sign("ša")]}
        content = [word, word, {"type": "LineBreak"}, {"type": "Divider"}, word]
        self.assertEqual(witnesses._tokens(content), ("ša", "ša", "", "ša"))
        self.assertEqual(witnesses._tokens([{"type": "AkkadianWord", "parts": [sign("i")]}]), ())

    def test_variants_duplicates_and_unusable_rows(self):
        records = [manuscript(1, "24"), manuscript(2, "7224", "2"),
                   manuscript(3, "25", kind="Quotation"), manuscript(4, "27", "3")]
        records[3].update(museumNumber=None, accession="11NT.3")
        unreadable = variant(1)
        unreadable["manuscripts"][0]["line"]["content"] = []
        rows = extract(I=chapter(records, [variant(1, 2, 3), variant(1)],
                                 [unreadable, variant(4)], [variant(1)]))
        self.assertEqual(rows, [witnesses.Reading("I", 2, "11NT.3", "11NT.3", ("ma",)),
                                witnesses.Reading("I", 3, "K.24", "K.24", ("ma",))])

    def test_transitive_groups_include_excluded_records_and_respect_tablet_scope(self):
        rows = extract(
            I=chapter([manuscript(1, "50", "1a", "A"), manuscript(2, "60", "1b")],
                      [variant(1, 2)]),
            II=chapter([manuscript(1, "50", "2a", "B", "Quotation"),
                        manuscript(2, "10", "2b", kind="Quotation"),
                        manuscript(3, "88", "1a"), manuscript(4, "99", "2a")],
                       [variant(1, 2, 3, 4)]),
            III=chapter([manuscript(1, "10")], [variant(1)]),
        )
        self.assertEqual({r.witness: r.group for r in rows},
                         {"K.50.A": "K.10", "K.60": "K.10", "K.10": "K.10",
                          "K.88": "K.88", "K.99": "K.99"})

    def test_missing_or_ambiguous_identity_fails_closed(self):
        valid = manuscript(1, "24")
        for data in (None, chapter([dict(valid, museumNumber=None)]), chapter([valid, valid]),
                     chapter([valid], [variant(2)])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                extract(I=data)
