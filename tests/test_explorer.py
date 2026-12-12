"""Cross-check the whole saved search and its reader-facing views offline."""

from collections import Counter, defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from scripts import explore, report
from scripts.retrieval import ensemble_score


class Details(HTMLParser):
    def __init__(self):
        super().__init__()
        self.groups = Counter()

    def handle_starttag(self, tag, attrs):
        if tag == "details":
            self.groups[dict(attrs)["data-status"]] += 1


class OfflineSnapshot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = explore.load_snapshot()

    def test_deduplication_matches_all_twelve_tablets(self):
        matches = defaultdict(list)
        for name in report.SB_TABLETS:
            source = report.FRAGMENTS_DIR / f"matches_SB_{name}.json"
            for row in json.loads(source.read_text(encoding="utf-8")):
                self.assertEqual(row["tablet"], name)
                matches[row["fragment_id"]].append(row)

        saved = json.loads((report.FRAGMENTS_DIR / "all_candidates.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(map(len, matches.values())), 5594)
        for group, linked in (("already_known", True), ("new_discoveries", False)):
            for record in saved[group]:
                fid = record["fragment_id"]
                options = matches.pop(fid)
                self.assertEqual(record["is_gilgamesh"], linked)
                self.assertEqual(record["score"], max(r["score"] for r in options))
                self.assertIn({k: record[k] for k in options[0]}, options)
        self.assertFalse(matches)

    def test_recompute_all_saved_scores_to_recorded_precision(self):
        _, _, pairs = self.snapshot
        for candidate, row in pairs:
            if row is None:
                self.assertEqual(candidate["fragment_id"], "IM.124479.G")
                continue
            std, tfidf = row["m1_standard"], row["m2_tfidf"]
            prediction = ensemble_score(
                std["gilg_rank"], std["gilg_in_top5"], tfidf["gilg_rank"], tfidf["gilg_in_top5"],
                row["m3_vocab"]["score"], row["m4_metadata"]["score"], row["methods_agreeing"],
            )
            # Both the final score and vocabulary input are rounded to 0.001.
            tolerance = 0.0005 + 0.0005 * 0.25 / 2 * 1.15
            self.assertAlmostEqual(row["ensemble_score"], prediction, delta=tolerance,
                                   msg=candidate["fragment_id"])

    def test_explorer_reports_all_decisions_and_incomplete_record(self):
        _, summary, pairs = self.snapshot
        self.assertEqual(list(summary.values()), [36158, 1306, 100, 99, 20, 17])
        parser = Details()
        parser.feed(explore.render_html(*self.snapshot))
        self.assertEqual(parser.groups, {
            "Reading list": 17, "Prior reference": 3, "Negative reference": 1,
            "Below threshold": 75, "Competing reading": 3, "Unscored": 1,
        })
        self.assertEqual(len(pairs), sum(parser.groups.values()))

    def test_hostile_catalogue_text_is_displayed_as_text(self):
        candidate, row = self.snapshot[2][0]
        card = explore.fragment_card(dict(candidate, fragment_id='X/<Y>"'), dict(row, notes="<script>x</script>"))
        self.assertIn("&lt;script&gt;", card)
        self.assertIn("X%2F%3CY%3E%22", card)
        self.assertNotIn("<script>", card)

    def test_cli_from_outside_the_checkout_without_site_packages(self):
        with TemporaryDirectory() as tmp:
            def run(*args):
                return subprocess.run(
                    [sys.executable, "-S", str(Path(explore.__file__).resolve()), *args],
                    cwd=tmp, text=True, capture_output=True, timeout=20,
                )

            self.assertIn("Negative reference", run("--fragment", "k.18518").stdout)
            self.assertIn("Unscored", run("--fragment", "IM.124479.G").stdout)
            self.assertNotEqual(run("--fragment", "no-such-record").returncode, 0)
            self.assertEqual(run("--html", "report.html").returncode, 0)
            self.assertEqual((Path(tmp) / "report.html").read_text(encoding="utf-8"),
                             explore.render_html(*self.snapshot))
