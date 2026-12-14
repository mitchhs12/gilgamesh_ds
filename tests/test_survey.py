"""Reconcile the unblinded survey with its frozen, review-level evidence."""

import csv
from importlib.util import find_spec
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts import gap_leads, survey, xi_probe
from scripts.gap_search import Gap, Reference
from scripts.witnesses import Reading

if find_spec("numpy"):
    from scripts import corpus_priority


class SurveyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = survey.load()
        cls.summary = cls.data["summary"]
        cls.cases = cls.data["cases"]

    def test_search_counts_and_scope(self):
        for key, expected in (("signs", (40021, 39995, 10924, 10452)),
                              ("archive", (23288, 23263, 393, 394))):
            stats = self.summary[key]
            self.assertEqual(tuple(stats[n] for n in ("records", "screened", "forward", "reverse")), expected)
            self.assertEqual(stats["records"], stats["screened"] + len(stats["excluded"]))
            self.assertEqual(len(stats["gaps"]), 67)
            for order in ("forward", "reverse"):
                self.assertEqual(sum(g[order] for g in stats["gaps"]), stats[order])
            self.assertEqual(sum(g["pair_edges"] == 2 and g["width"] <= 2 for g in stats["gaps"]), 19)
        self.assertEqual(self.summary["archive"]["duplicates"], ["K.5808"])
        self.assertEqual(self.summary["archive"]["ml_rows"], 393)
        self.assertEqual(self.summary["signs"]["other_as_good"], 10312)

    def test_current_reading_review(self):
        ids = {r["id"] for r in self.cases}
        self.assertEqual(len(ids), 38)
        self.assertTrue(ids.isdisjoint(gap_leads.lead_ids()))
        self.assertEqual(ids, set(self.data["hashes"]))
        self.assertTrue(all(len(v) == 2 for v in self.data["hashes"].values()))
        self.assertEqual(sum(c["split"] for c in self.cases), 2)
        regular = [r["evidence"] for r in self.cases if not r["split"] and r["evidence"]]
        self.assertEqual(len(regular), 23)
        self.assertEqual(sum(r["location_rank"] == 1 for r in regular), 15)
        for r in regular:
            self.assertTrue(r["left_bigram"] and r["right_bigram"] and r["eligible"])
        self.assertEqual([r["id"] for r in self.cases if r["links"]], ["K.3447"])
        self.assertIn("Letter of Gilgamesh", next(r["note"] for r in self.cases if r["id"] == "Ni.2869"))

    def test_files_consistent_and_safe(self):
        html = survey.html(self.data)
        d = json.loads(html.split('id="payload" type="application/json">')[1].split("</script>")[0])
        self.assertEqual(d["cases"], self.cases)
        self.assertNotIn("</script><script>", survey.html({"summary":{}, "cases":["</script><script>"]}))
        with TemporaryDirectory() as directory:
            for func, data, expected in [(survey.cases_csv, self.cases, 38),
                                         (survey.survey_csv, self.summary, 67)]:
                path = Path(directory) / "evidence.csv"
                func(path, data)
                with path.open(encoding="utf-8", newline="") as f:
                    rows = list(csv.DictReader(f))
                self.assertEqual(len(rows), expected)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_split_probe_requires_remnant_and_continuity(self):
        ref = Reference([Reading("XI", 1, "a", "a", ("a","b","c")),
                         Reading("XI", 3, "a", "a", ("m","n","o"))], {"XI":3})
        search = ref.masked(Gap("XI",2,1))
        a, b = dict(tokens=list("abcd"), label="1"), dict(tokens=list("mno"), label="2")
        record = {"id":"T", "runs":[[a,b]]}
        e, _ = survey.split_evidence(record, search)
        self.assertEqual(e["score"], 1.0)
        self.assertIsNone(e["location_rank"])
        self.assertEqual(e["lines"][1]["tokens"], ["d"])
        self.assertIsNone(survey.split_evidence(dict(record,runs=[[a],[b]]), search)[0])
        self.assertIsNone(survey.split_evidence(dict(record,runs=[[dict(a,tokens=list("abc")),b]]), search)[0])

    @unittest.skipUnless(find_spec("numpy"), "Install NumPy for the ranker")
    def test_fusion_keeps_ties_work_local_and_reversal_separate(self):
        hits = [{"gap":"I/2","id":x,"reverse":False,"width":1,"score":v,"run":0,"offset":1}
                for x,v in zip("abc", [0.8,0.8,0.6])]
        hits += [dict(hits[0],gap="IX/4"),dict(hits[0],reverse=True)]
        corpus_priority.attach_margins(hits, [1.,1.,2.,1.,999.])
        self.assertEqual(hits[0]["score_rank"], 2)
        self.assertEqual(hits[0]["ml_rank"], 3)
        self.assertEqual(hits[3]["ml_rank"], 1)
        self.assertNotIn("fusion", hits[-1])
        self.assertEqual([unique for h,unique in corpus_priority.best_by_gap(hits)], [False,True])
        self.assertEqual([h["id"] for h,unique in corpus_priority.best_by_gap(hits,"fusion")], ["c","a"])
