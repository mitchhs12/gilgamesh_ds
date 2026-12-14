"""Integration checks for score isolation, equal context and reference coverage."""

import csv
import json
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path

if find_spec("numpy"):
    from scripts import window_study as study


@unittest.skipUnless(find_spec("numpy"), "install NumPy to run the passage study")
class WindowStudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = study.run()
        cls.cohorts = dict(study.cohorts(cls.rows))

    def test_weights_and_ineligible_fallback(self):
        self.assertEqual(study.combine(5, []), 5)
        self.assertEqual(study.combine(5, [3]), 4)
        self.assertEqual(study.combine(5, [1, 5]), 4)
        for r in self.rows:
            if not r["sides"]:
                for key in study.METHODS:
                    self.assertEqual(r[key], r[key + "_multi"])
            if r["positive"] and r["uncovered"]:
                self.assertIsNone(r["center_rank"])
                if not r["supported"]:
                    self.assertIsNone(r["ordered_rank"])

    def test_original_models_replay_and_frozen_windows(self):
        for name, pairs, base, multi in [
            ("original", 37, 26, 30), ("transfer", 20, 19, 13), ("stress", 42, 34, 29)
        ]:
            rows = self.cohorts[name]
            self.assertEqual(study.controls.paired(rows, "ranker")[0], base)
            matched = study.usable(rows)
            self.assertEqual(len(matched), pairs * 2)
            self.assertEqual(study.controls.paired(matched, "ranker_multi")[0], multi)
            self.assertEqual(study.rate(matched, "contrast"), study.rate(matched[::-1], "contrast"))
        self.assertEqual(len(study.usable(self.rows)), 2 * (37 + 20 + 42 + 17 + 30))
        self.assertEqual(sum(r["ordered_rank"] is not None and r["ordered_rank"] <= 10
                             for r in self.rows if r["positive"] and r["uncovered"]), 3)

    def test_filter_cannot_mix_pairs_from_different_panels(self):
        first = study.paired_subset(self.rows, lambda p, n: p["pair"] == 1)
        self.assertEqual(len(first), 8)
        with self.assertRaises(ValueError):
            study.rate(first, "pooled")
        with self.assertRaises(ValueError):
            study.usable(first + first)
        with self.assertRaisesRegex(ValueError, "query manuscript"):
            row = self.rows[0]
            fake = type("Fake", (), {"training_groups": {row["group"]}})()
            study.assess(fake, "test", 1, [(1, [row, row])], {})

    def test_attention_to_reused_rows_and_audit(self):
        audit = self.cohorts["audit"]
        self.assertEqual(len(audit), 60)
        self.assertTrue(all(not (r["supported"] or r["shared"] or r["indexed"]) for r in audit))
        self.assertTrue(all(set(r["sides"]) == {-1, 1} for r in audit))
        self.assertTrue(any(r["shared"] for r in self.cohorts["original"]))
        self.assertEqual(len({r["id"] for r in self.rows}), len(self.rows))

    def test_summary_and_safe_export(self):
        text = study.report(self.rows)
        self.assertIn("23 to 30", text)
        self.assertIn("23 to 25", text)
        self.assertIn("Disjoint audit", text)
        page = study.render_html(self.rows)
        embedded = page.split('id="payload" type="application/json">')[1].split("</script>")[0]
        items = json.loads(embedded)["rows"]
        self.assertNotIn("</script><script>", study.render_html([{"tokens":["</script><script>"]}]))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "predictions.csv"
            study.write_csv(path, self.rows)
            with path.open(encoding="utf-8", newline="") as f:
                table = list(csv.DictReader(f))
        self.assertEqual(len(items), len(self.rows))
        for row, item in zip(table, items, strict=True):
            self.assertEqual(row["id"], item["id"])
            self.assertEqual(float(row["contrast_multi"]), item["contrast_multi"])
