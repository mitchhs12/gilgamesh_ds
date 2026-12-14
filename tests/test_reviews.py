"""Synthetic, partial review exports for the blinded manuscript study."""

import unittest

from scripts.reviews import compare


PACKET = {"study": "ab1234567890cdef",
          "items": [{"id": key, "tokens": ["hidden"]} for key in "ABCDEF"]}


def export(**answers):
    return {"study": PACKET["study"], "reviews": [
        {"id": key, "label": value, "note": "private"} for key, value in answers.items()]}


class ReviewTest(unittest.TestCase):
    def test_partial_agreement_includes_uncertain_and_flags_one_sided_uncertainty(self):
        a = export(A="gilgamesh", B="other", C="uncertain", D="other", E="uncertain")
        b = export(D="uncertain", C="uncertain", B="gilgamesh", A="gilgamesh")
        report = compare(PACKET, a, b)
        self.assertIn("2/4 (50.0%)", report)
        self.assertIn("| 1 | 5 | 1 | 2 |", report)
        self.assertIn("| 2 | 4 | 2 | 2 |", report)
        self.assertIn("Different answers (2)** `B`, `D`", report)
        self.assertIn("Either reviewer uncertain (3)** `C`, `D`, `E`", report)
        for private in ("private", "hidden", "gilgamesh"):
            self.assertNotIn(private, report)

    def test_no_joint_answers(self):
        report = compare(PACKET, export(A="other"), export(B="other"))
        self.assertIn("unavailable", report)
        self.assertIn("Different answers (0)", report)

    def test_malformed_reviews_in_either_file_are_rejected(self):
        valid = export(A="other")
        row = valid["reviews"][0]
        for bad in (None, {}, dict(valid, study="0000000000000000"), export(X="other"),
                    export(A="yes"), dict(valid, reviews=[row, row]), dict(valid, reviews=""),
                    dict(valid, reviews=[None]), dict(valid, reviews=[dict(row, note=3)])):
            with self.subTest(bad=bad):
                for pair in ((valid, bad), (bad, valid)):
                    with self.assertRaises(ValueError):
                        compare(PACKET, *pair)

    def test_ambiguous_packet_rejected(self):
        for items in ([], PACKET["items"] * 2, [{"id": "A", "tokens": []}]):
            with self.subTest(items=items), self.assertRaises(ValueError):
                compare(dict(PACKET, items=items), export(A="other"), export(A="other"))
