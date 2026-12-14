"""Keep printed lines, missing rows, simulation coverage and exploratory matches distinct."""

import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts import gap_dossier as ds
from scripts.gap_search import Gap, Reference
from scripts.witnesses import Reading


class DossierTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gaps, cls.leads = ds.run()
        cls.xi = next(g for g in cls.gaps if g["tablet"] == "XI" and g["label"] == "286")

    def test_display_and_edition_coordinates(self):
        self.assertEqual(len(self.gaps), 67)
        self.assertEqual(sum(g["width"] for g in self.gaps), 138)
        self.assertEqual(sum(g["retained"] > 0 for g in self.gaps), 29)
        self.assertEqual(sum(bool(g["before"] and g["after"]) for g in self.gaps), 38)
        self.assertEqual([(g["label"], g["start"]) for g in self.gaps if g["tablet"] == "XI"],
                         [("74a",75),("286",287)])
        self.assertEqual(len({(g["tablet"],g["start"]) for g in self.gaps}), 67)
        self.assertEqual(ds.printed({"number":1,"hasPrime": True,"prefixModifier":"d"}), "d+1′")

    def test_xi_does_not_promote_weak_overlap(self):
        self.assertEqual(self.xi["retained"], 0)
        self.assertEqual(self.xi["before"][0]["witness"], "K.2252")
        self.assertEqual(self.xi["after"][0]["witness"], "K.2252")
        self.assertEqual(self.xi["split"], {"cuts":17,"joint":1,"anchored":0})
        all_windows = [w for r in self.xi["results"] for w in r["alternatives"]]
        self.assertEqual(len(all_windows), 83)
        good = [r for r in all_windows if r["eligible"]]
        self.assertEqual(len(good), 4)
        self.assertFalse(any(x["score"] for x in good))
        self.assertTrue(all(x["score"] == max(w["score"] for w in x["alternatives"])
                            for x in self.xi["results"]))

    def test_screen_has_a_positive_control_and_rejects_tied_candidates(self):
        a, b = ("a","b","c"), ("m","n","o")
        ref = Reference([Reading("I",1,"A","A",a), Reading("I",3,"B","B",b)], {"I":3})
        search = ref.masked(Gap("I",2,1))
        lead = {"id":"test","runs":[[{"tokens":t} for t in [a,("d","e","f"),b]]]}
        self.assertTrue(ds.compare(search, [lead])[0][0]["flag"])
        self.assertFalse(ds.compare(search, [lead, dict(lead,id="second")])[0][0]["flag"])
        lead["runs"][0][1]["tokens"] = []
        result = ds.compare(search, [lead])[0][0]
        self.assertEqual(result["score"], 1)
        self.assertFalse(result["flag"])

    def test_every_window_auditable_and_every_pair_in_csv(self):
        windows = [w for g in self.gaps for r in g["results"] for w in r["alternatives"]]
        self.assertEqual(len(windows), 4466)
        self.assertFalse(any(r["flag"] or (r["left_bigram"] and r["right_bigram"]) for r in windows))
        self.assertEqual(sum(g["eligible"] for g in self.gaps if g["before"] and g["after"]), 104)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "out.csv"
            ds.export(path, self.gaps, self.leads)
            with path.open(encoding="utf-8", newline="") as f:
                records = list(csv.DictReader(f))
        self.assertEqual(len(records), 67 * 17)
        self.assertTrue(all(None not in r and None not in r.values() for r in records))
        page = ds.html(self.gaps, self.leads)
        payload = json.loads(page.split('id="payload" type="application/json">')[1].split("</script>")[0])
        self.assertEqual(len(payload["gaps"]), 67)
        self.assertNotIn("</script><script>", ds.html([], [{"notes":"</script><script>"}]))
