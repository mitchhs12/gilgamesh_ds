"""A frozen cross-work comparison, including the boundary between key and reviewer."""

import csv
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts import control_panel as cp, controls as study
from scripts.witnesses import Reading, extract_readings


class ControlStudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pairs, cls.refs = study.load_panel()
        cls.packet = study.packet(cls.pairs)
        cls.scores = study.score(cls.packet, cls.refs)
        cls.rows = study.unblind(cls.pairs, cls.scores, cls.refs)

    def test_panel_balance_and_group_isolation(self):
        self.assertEqual(Counter(y["chapter"] for x, y in self.pairs), {k: 16 for k in cp.SOURCES})
        reference_groups = {r.group for r in self.refs}
        self.assertEqual((len(self.refs), len(reference_groups)), (2463, 38))
        self.assertFalse(any(cp.held_out(g) for g in reference_groups))
        self.assertEqual(len({r["group"] for r in self.rows if r["positive"]}), 28)
        self.assertTrue(reference_groups.isdisjoint({r["group"] for r in self.rows}))
        self.assertTrue({r.witness for r in self.refs}.isdisjoint({r["witness"] for r in self.rows}))
        for x, y in self.pairs:
            self.assertEqual(cp.stratum(x), cp.stratum(y))
            self.assertTrue(x["editions"] and y["editions"])
        self.assertEqual(len({(r["chapter"],r["position"]) for r in self.rows}), 128)

    def test_blind_data_contains_only_study_and_anonymous_readings(self):
        html = study.html(self.packet)
        embedded = json.loads(html.split('id="payload">')[1].split("</script>")[0])
        self.assertEqual(embedded, self.packet)
        self.assertEqual(set(embedded), {"items", "study"})
        self.assertEqual(embedded["study"], "ae3de356bb20bb82")
        self.assertEqual(len({r["id"] for r in embedded["items"]}), 128)
        self.assertTrue(all(set(row) == {"id", "tokens"} for row in embedded["items"]))
        self.assertTrue(all(r["witness"] not in html for r in self.rows))
        self.assertNotIn("</script><script>", study.html({"test": "</script><script>"}))
        # Permuting pairs and swapping labels cannot affect the anonymous readings or order.
        self.assertEqual(embedded, study.packet([(y, x) for x, y in reversed(self.pairs)]))

    def test_scorer_is_invariant_to_query_ids_and_order(self):
        a, b = self.packet["items"][:2]
        swapped = [dict(b, id="new"), dict(a, id="other")]
        scores = study.score({"items": swapped}, self.refs)
        self.assertEqual(scores["new"], self.scores[b["id"]])
        self.assertEqual(scores["other"], self.scores[a["id"]])

    def test_quarantine_transitive_group_even_if_blocked_member_has_no_text(self):
        def ms(num, stem):
            return {"id": num, "museumNumber": {"prefix":"X", "number":str(num)}, "type":"Library",
                    "siglumDisambiguator":stem, "provenance":"here", "period":"then"}
        part = {"type":"Reading","cleanValue":"a","value":"a","erasure":"NONE","enclosureType":[],
                "nameParts":[{"type":"ValueToken","enclosureType":[],"erasure":"NONE"}]}
        line = {"content":[{"type":"Word","parts":[part]}]}
        data = {"manuscripts":[ms(1,"ᴱⅠa"), ms(2,"ᴱⅠb"), ms(3,"2")],
                "lines":[{"variants":[{"manuscripts":[{"manuscriptId":i,"line":line} for i in (2,3)]}]}]}
        self.assertEqual(extract_readings([("erra",data)], blocked_bases={"X.1"}),
                         [Reading("erra",1,"X.3","X.3",("a",))])

    def test_cf_also_excludes_parallel(self):
        line = {"variants":[{"parallelLines":[{"hasCf":True,"text":{"genre":"L","category":1,"index":4}}]}]}
        self.assertTrue(cp.parallel(line, {4}))
        self.assertFalse(cp.parallel(line, {2,5,6,10}))

    def test_boundary_ties_and_paired_wins(self):
        rows = [{"positive": p, "score": s, "pair": i} for p, s, i in
                [(True, 1, 1), (False, .4, 1), (True, .4, 2), (False, .4, 2)]]
        lo, hi, avg = study.budget_range(rows, "score", 2)
        self.assertEqual((lo,hi), (1,2))
        self.assertAlmostEqual(avg, 1 + 1/3)
        self.assertEqual(study.paired(rows, "score"), (1,1,0))

    def test_replay_and_separate_first_stage(self):
        overlap = study.rank(self.rows, "overlap")
        self.assertEqual(study.hits(overlap[:100]), 54)
        for method, expected, counts in (("overlap",14,(39,4,21)), ("bm25",15,(41,0,23))):
            full = study.rank(self.rows, method)
            self.assertEqual(study.hits(full[:17]), expected)
            self.assertEqual(study.hits(study.rank(overlap[:100], method)[:17]), expected)
            self.assertEqual(study.paired(self.rows, method), counts)
        self.assertEqual(Counter(study.group_deltas(self.rows)), {0:3, 1:8, 2:1})
        report = study.report(self.rows, self.refs, self.packet["study"])
        self.assertIn("22 / 0 / 20", report)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "key.csv"
            study.write_key(path, self.rows)
            with path.open(encoding="utf-8", newline="") as f:
                key = list(csv.DictReader(f))
        self.assertEqual({r["review_id"] for r in key}, set(self.scores))
        self.assertEqual(sum(not r["bm25_rank_after_overlap100"] for r in key), 28)
