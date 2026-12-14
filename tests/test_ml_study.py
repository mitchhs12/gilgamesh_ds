"""Replay the frozen study with the same manuscript exclusions used for inference."""

import csv
import json
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path

if find_spec("numpy"):
    import numpy as np
    from scripts import controls, learned_ranker, ml_stress, ml_study as study


@unittest.skipUnless(find_spec("numpy"), "install NumPy for the machine learning study")
class StudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model, cls.original, cls.hard, cls.second = study.panels()
        cls.stress = study.stress_test()

    def test_outer_folds_are_disjoint_and_every_pair_scored_once(self):
        _, refs = controls.load_panel()
        held_groups = set()
        seen = []
        for fold, training, held in study.stress_folds(ml_stress.load(), refs):
            groups = {x["group"] for _, (x, _) in held}
            self.assertTrue(groups.isdisjoint(held_groups))
            self.assertTrue(groups.isdisjoint(r.group for r in training))
            held_groups.update(groups)
            actual = [r["pair"] for r in self.stress if r["fold"] == fold and r["positive"]]
            self.assertCountEqual(actual, [i for i, _ in held])
            seen.extend(actual)
        self.assertEqual(len(held_groups), 18)
        self.assertEqual(sorted(seen), list(range(1, 55)))

    def test_fixed_outcomes_and_nested_subsets(self):
        self.assertEqual([len(rows)//2 for rows in (self.original, self.hard, self.second, self.stress)],
                         [64, 42, 32, 54])
        primary = study.only(self.hard, "singleton")
        self.assertEqual([len(primary), len(study.strict(primary)), len(study.strict(self.second))],
                         [32, 18, 44])
        self.assertEqual(controls.paired(self.hard, "ranker"), (26, 0, 16))
        self.assertEqual(controls.paired(self.hard, "overlap"), (22, 3, 17))
        self.assertEqual(controls.paired(self.second, "ranker"), (19, 0, 13))
        self.assertEqual(controls.paired(self.stress, "ranker"), (34, 0, 20))
        self.assertEqual(controls.paired(self.stress, "context"), (37, 0, 17))
        self.assertEqual([study.at_k(self.original, name) for name in learned_ranker.METHODS],
                         [14, 15, 11, 11, 16])
        self.assertEqual(study.at_k(controls.rank(self.original, "overlap")[:100], "ranker"), 16)

    def test_diagnostic_ablation_does_not_encode_order_or_change_main_features(self):
        a, b = ("a", "b", "c"), ("a", "c", "b")
        for mode in ("signs", "pooled"):
            probe = learned_ranker.ContextModel([a], [b], representation=mode)
            np.testing.assert_allclose(probe.predict([a, b]), [0, 0], atol=1e-12)
        self.assertEqual(len(self.model.coef), 4)
        with self.assertRaises(ValueError):
            learned_ranker.ContextModel([a], [b], representation="unrecognized")

    def test_resampling_uses_matched_differences(self):
        a = study.paired_resampling(self.hard, "overlap", draws=100)
        b = study.paired_resampling(self.hard[::-1], "overlap", draws=100)
        np.testing.assert_array_equal(a, b)
        np.testing.assert_array_equal(study.paired_resampling(self.hard, "ranker", draws=100), [0, 0])

    def test_exports_line_up_and_payload_cannot_escape(self):
        rows = study.export_rows(self.original, self.second, self.stress)
        html = study.render_html(rows)
        data = json.loads(html.split('id="payload" type="application/json">')[1].split("</script>")[0])
        self.assertEqual(len(data["rows"]), 300)
        self.assertNotIn("</script><script>", study.render_html([dict(test="</script><script>")]))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "predictions.csv"
            study.write_predictions(path, rows)
            with path.open(encoding="utf-8", newline="") as f:
                saved = list(csv.DictReader(f))
        self.assertEqual(len(saved), 300)
        for row, record in zip(data["rows"], saved, strict=True):
            self.assertEqual(row["id"], record["id"])
            self.assertEqual(row["ranker"], float(record["ranker"]))
        report = study.report(self.model, self.original, self.hard, self.second, self.stress)
        self.assertIn("26 of 42", report)
        self.assertIn("19 of 32", report)
