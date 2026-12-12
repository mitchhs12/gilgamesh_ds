"""Verify the saved research snapshot with only the Python standard library."""

import json
import unittest
from collections import Counter
from unittest.mock import patch

from scripts import assemble, gap_matcher, report


class ReportsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.views = report.build_reports()
        cls.records = json.loads((report.FRAGMENTS_DIR / "ensemble.json").read_text(encoding="utf-8"))

    def test_markdown_matches_saved_results(self):
        for name, text in self.views.items():
            with self.subTest(name=name):
                self.assertEqual(text, (report.OUTPUT_DIR / name).read_text(encoding="utf-8"))

    def test_complete_disjoint_line_counts(self):
        self.assertEqual(assemble.classify_line("[ab]cd"), "partial")
        self.assertEqual(assemble.classify_line("[abc]d"), "fragmentary")
        self.assertEqual(assemble.classify_line("[...]"), "missing")
        self.assertEqual(assemble.classify_line("a[b] cd"), "partial")
        totals, table = report.preservation()
        expected = Counter(total=2683, complete=1071, partial=1071, fragmentary=302,
                           reconstructed=101, missing=138)
        self.assertEqual(totals, expected)
        self.assertIn(table, self.views["final_report.md"])
        self.assertIn("| X | 325 | 96 | 129 | 63 | 30 | 7 |", table)
        self.assertEqual(sum(v for k, v in totals.items() if k != "total"), totals["total"])

    def test_gap_count_uses_the_same_line_status(self):
        gaps = [g for name in assemble.SB_TABLETS for g in gap_matcher.get_gaps_from_chapter(name)]
        self.assertEqual(len(gaps), 67)
        self.assertEqual(sum(g["num_missing"] for g in gaps), 138)
        self.assertEqual(gaps[0]["start_line"], 78)

    def test_both_reading_copies_match_source(self):
        text = assemble.render_epic()
        for directory in (report.ROOT, report.OUTPUT_DIR):
            self.assertEqual(text, (directory / "epic_of_gilgamesh.txt").read_text(encoding="utf-8"))
        self.assertEqual(sum(line.startswith("▒ ") for line in text.splitlines()), 302)

    def test_missing_tablet_never_produces_partial_totals(self):
        with patch.object(assemble, "RAW_DIR", report.ROOT / "no-tablets"):
            with self.assertRaisesRegex(ValueError, "tablet I"):
                report.preservation()
            with self.assertRaisesRegex(ValueError, "tablets"):
                assemble.render_epic()

    def test_controls_and_shortlist_are_disjoint(self):
        records = {r["fragment_id"]: r for r in self.records}
        self.assertEqual(len(records), 99)
        self.assertEqual(report.disposition(records["K.18518"]), "Negative reference")
        self.assertEqual(report.disposition(records["K.15643"]), "Below threshold")
        shortlist = [r for r in self.records if report.disposition(r) == "Shortlisted"]
        self.assertEqual(Counter(r["methods_agreeing"] for r in shortlist), {4: 3, 3: 17})
        final = self.views["final_report.md"]
        reading = final.split("## Reading list (17)\n")[1].split("### Evidence")[0]
        self.assertIn("IM.124479.G", final)
        self.assertIn("| V | 0.410 | 2/4 |", self.views["ensemble.md"])
        for r in self.records:
            fid = r["fragment_id"]
            with self.subTest(fragment=fid):
                self.assertEqual(self.views["ensemble.md"].count(report.link(r)), 1)
                self.assertEqual(report.link(r) in reading,
                                 r in shortlist and fid not in report.ALTERNATIVE_READINGS)

    def test_partial_results_are_allowed_but_inconsistent_runs_are_rejected(self):
        r = self.records[0]
        source = {"fragment_id": r["fragment_id"], "tablet": r["hunt_tablet"], "score": 0.8, "overlap_size": 7}
        hunt = {"new_discoveries": [source], "already_known": []}
        report.validate_run(hunt, [], [])
        for bad, message in (
            ([r, r], "Duplicate fragment"),
            ([dict(r, hunt_tablet="unrelated")], "first-pass selection"),
            ([dict(r, already_known=True, ruled_out=True)], "Conflicting reference flags"),
        ):
            with self.assertRaisesRegex(ValueError, message):
                report.validate_run(hunt, [], bad)

    def test_rendering_uses_inputs_not_snapshot_counts(self):
        row = dict(self.records[0], fragment_id="Synthetic", already_known=False,
                   ruled_out=False, ensemble_score=0.501, methods_agreeing=3,
                   description="A | B\n<test>", notes="")
        output = report.render_ensemble([row])
        self.assertIn("Shortlisted (1)", output)
        self.assertIn("0.501 | 3/4", output)
        self.assertIn("A &#124; B &lt;test&gt;", output)
        self.assertNotIn("K.19276", output)
        self.assertIn("Shortlisted (0)", report.render_ensemble([]))
        self.assertIn("0 fragments", report.render_classification([]))
