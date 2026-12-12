"""Check the saved run and exercise both ranking passes without calling eBL."""

import json
import unittest
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from scripts.retrieval import priority_level, reference_flags, shortlist, supporting_signals

ROOT = Path(__file__).resolve().parents[1]


class RetrievalRules(unittest.TestCase):
    def test_reference_precedence(self):
        for text in ("probably not Gilgameš X 230ff. [ZsF]", "BGE 3. Nicht Gilgamesch"):
            self.assertEqual(reference_flags(text), (False, True))
        self.assertEqual(reference_flags("George BGE 2003"), (True, False))
        self.assertEqual(reference_flags("Unclassified"), (False, False))

    def test_signal_boundaries_use_saved_precision(self):
        self.assertEqual(supporting_signals(5, 5, 3, 0.3 - 0.1), 4)
        self.assertEqual(supporting_signals(6, 6, 2, 0.19), 0)

    def test_score_and_agreement_cutoffs(self):
        self.assertEqual(priority_level(0.349, 4), "LOW")
        self.assertEqual(priority_level(0.350, 3), "MEDIUM")
        self.assertEqual(priority_level(0.499, 4), "MEDIUM")
        self.assertEqual(priority_level(0.500, 3), "HIGH")
        self.assertEqual(priority_level(0.650, 2), "MEDIUM")
        self.assertEqual(priority_level(0.650, 3), "VERY HIGH")

    def test_shortlist_ties_are_independent_of_response_order(self):
        rows = [{"fragment_id": str(i), "overlap_size": 5, "score": 0.5} for i in range(110)]
        rows.extend([
            {"fragment_id": "too short", "overlap_size": 4, "score": 1.0},
            {"fragment_id": "best", "overlap_size": 5, "score": 0.8},
        ])
        selected = shortlist(rows)
        self.assertEqual(len(selected), 100)
        self.assertEqual(selected[0]["fragment_id"], "best")
        self.assertEqual(selected, shortlist(rows[::-1]))

    def test_saved_priorities_and_exclusions(self):
        path = ROOT / "data" / "fragments"
        hunt = json.loads((path / "all_candidates.json").read_text(encoding="utf-8"))
        selected = {r["fragment_id"] for r in shortlist(hunt["new_discoveries"])}
        records = json.loads((path / "ensemble.json").read_text(encoding="utf-8"))
        self.assertTrue(records)
        self.assertEqual(len(records), len({r["fragment_id"] for r in records}))
        for row in records:
            with self.subTest(fragment=row["fragment_id"]):
                self.assertIn(row["fragment_id"], selected)
                self.assertFalse(row["already_known"] and row["ruled_out"])
                votes = supporting_signals(
                    row["m1_standard"]["gilg_rank"], row["m2_tfidf"]["gilg_rank"],
                    row["m3_vocab"]["hits"], row["m4_metadata"]["score"],
                )
                self.assertEqual(row["methods_agreeing"], votes)
                self.assertEqual(row["level"], priority_level(row["ensemble_score"], row["methods_agreeing"]))
                if reference_flags(row["notes"])[1]:
                    self.assertTrue(row["ruled_out"])


@unittest.skipUnless(find_spec("ebl_ngrams"), "install requirements.txt to test the live pipeline offline")
class PipelineTest(unittest.TestCase):
    def setUp(self):
        from scripts import classify, corpus, ensemble, hunt

        self.corpus = corpus
        self.steps = hunt, classify, ensemble
        root = Path(self.enterContext(TemporaryDirectory()))
        self.data = root / "fragments"
        self.output = root / "output"
        self.enterContext(patch.object(corpus, "CACHE_DIR", root / "cache"))
        corpus.chapters.cache_clear()
        self.addCleanup(corpus.chapters.cache_clear)
        for step in self.steps:
            self.enterContext(patch.multiple(step, FRAGMENTS_DIR=self.data, OUTPUT_DIR=self.output,
                                             tqdm=lambda items, **_: items))
        self.get = self.enterContext(patch.object(corpus.requests, "get"))

    def test_failed_link_lookup_is_not_a_negative_match(self):
        self.get.return_value.raise_for_status.side_effect = self.corpus.requests.HTTPError("503")
        with self.assertRaises(self.corpus.requests.HTTPError):
            self.corpus.fragment_links("Test.1")
        self.assertFalse((self.corpus.CACHE_DIR / "links" / "Test.1.json").exists())

    def test_invalid_response_is_not_cached(self):
        self.get.return_value.json.return_value = {"message": "try later"}
        with self.assertRaises(ValueError):
            self.corpus.fragment_links("Test.1")
        self.assertFalse((self.corpus.CACHE_DIR / "links" / "Test.1.json").exists())

    def test_unavailable_requires_opt_in_and_only_skips_403_or_404(self):
        selected = [{"fragment_id": "IM.124479.G"}]
        for status in (401, 403, 404, 429, 500):
            with self.subTest(status=status):
                response = self.corpus.requests.Response()
                response.status_code = status
                self.get.return_value = response
                with self.assertRaises(self.corpus.requests.HTTPError):
                    self.corpus.load_selected(selected)
                if status in (403, 404):
                    with self.assertLogs("scripts.corpus", level="WARNING") as logs:
                        with self.assertRaisesRegex(RuntimeError, "All selected"):
                            self.corpus.load_selected(selected, skip_unavailable=True)
                    self.assertIn(f"IM.124479.G (HTTP {status})", logs.output[0])
                else:
                    with self.assertRaises(self.corpus.requests.HTTPError):
                        self.corpus.load_selected(selected, skip_unavailable=True)
        self.get.side_effect = self.corpus.requests.Timeout()
        with self.assertRaises(self.corpus.requests.Timeout):
            self.corpus.load_selected(selected, skip_unavailable=True)

    def test_unavailable_fragment_does_not_change_the_cutoff(self):
        rows = [{"fragment_id": f"T.{i:03}", "score": 1.0, "overlap_size": 6} for i in range(101)]
        requests = self.corpus.requests

        def fetch(fid):
            if fid == "T.050":
                response = requests.Response()
                response.status_code = 404
                response.raise_for_status()
            return fid, {}

        with patch.object(self.corpus, "fragment", side_effect=fetch):
            with self.assertLogs("scripts.corpus", level="WARNING"):
                loaded = self.corpus.load_selected(shortlist(rows[::-1]), skip_unavailable=True)
        self.assertEqual([r for r, _, _ in loaded], rows[:50] + rows[51:100])

    def test_fresh_search_and_cached_replay(self):
        # Two exact matches, one already linked and one with a negative citation.
        # A third fragment has no overlap. Use the actual upstream matcher.
        hunt, classify, ensemble = self.steps
        signs = "A B C D E F"
        manuscript = {
            "provenance": "Nineveh", "period": "Neo-Assyrian", "type": "A",
            "siglumDisambiguator": "1", "colophon": {"numberOfLines": 0},
            "unplacedLines": {"numberOfLines": 0},
        }
        gilg = {"genre": "L", "category": 1, "index": 4}
        chapters = [
            {"textId": gilg, "stage": "Standard Babylonian", "name": name,
             "manuscripts": [manuscript], "signs": [signs]}
            for name in hunt.SB_TABLETS
        ]
        chapters.append(dict(chapters[0], textId=dict(gilg, index=9), signs=["ZZ YY WW"]))
        fixtures = {
            "corpus/all-signs": chapters,
            "fragments/all-signs": [
                {"_id": "Test.1", "signs": signs}, {"_id": "Test.2", "signs": signs},
                {"_id": "Test.3", "signs": "ZZ YY WW"},
            ],
            "fragments/Test.1/corpus": {"manuscriptAttestations": [{"text": gilg}]},
            "fragments/Test.2/corpus": {"manuscriptAttestations": []},
            "fragments/Test.2": {"signs": signs, "notes": {"text": "Probably not Gilgameš."}},
        }

        def get(url, timeout):
            self.assertGreater(timeout[0], 0)
            response = Mock()
            response.json.return_value = fixtures[url.removeprefix("https://www.ebl.lmu.de/api/")]
            return response

        self.get.side_effect = get
        for step in self.steps:
            step.main()
        self.assertEqual(self.get.call_count, len(fixtures))
        self.assertTrue((self.corpus.CACHE_DIR / "chapter_corpus.json").is_file())
        self.assertFalse(list(self.corpus.CACHE_DIR.rglob("*.pkl")))
        snapshot = (self.data / "ensemble.json").read_text()
        (result,) = json.loads(snapshot)
        self.assertEqual(result["fragment_id"], "Test.2")
        self.assertEqual(result["hunt_tablet"], "I")
        self.assertTrue(result["ruled_out"])
        self.assertFalse(result["already_known"])
        self.assertIn("Test.2", (self.output / "classification.md").read_text())
        self.corpus.chapters.cache_clear()
        self.get.side_effect = AssertionError("Unexpected request on cached replay")
        for step in self.steps:
            step.main()
        self.assertEqual((self.data / "ensemble.json").read_text(), snapshot)

        # Simulate a record becoming inaccessible after the initial screen.
        # Both ranking commands must stay strict by default and preserve the
        # previous output on failure, then support the same explicit opt-in.
        hunt_data = json.loads((self.data / "all_candidates.json").read_text())
        rows = hunt_data["new_discoveries"]
        rows.append(dict(rows[0], fragment_id="Test.4"))
        (self.data / "all_candidates.json").write_text(json.dumps(hunt_data))
        self.get.side_effect = None
        response = self.corpus.requests.Response()
        response.status_code = 403
        self.get.return_value = response
        for command, filename in [(classify, "classification.json"), (ensemble, "ensemble.json")]:
            path = self.data / filename
            before = path.read_text()
            with self.assertRaises(self.corpus.requests.HTTPError):
                command.main()
            self.assertEqual(path.read_text(), before)
            with self.assertLogs("scripts.corpus", level="WARNING") as logs:
                command.main(skip_unavailable=True)
            self.assertIn("Test.4 (HTTP 403)", logs.output[0])
            self.assertEqual(path.read_text(), before)
