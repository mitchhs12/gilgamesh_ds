"""Offline support checks for the supplementary review of previously unselected passages."""

import json
import unittest
from collections import defaultdict

from scripts import gap_search, neighbor_review as review, outer_context as outer
from scripts.witnesses import Reading


class OuterWindowTest(unittest.TestCase):
    def test_novel_pair_must_be_adjacent_in_an_external_line_and_not_on_an_edge(self):
        gap = gap_search.Gap("I", 3, 1)
        refs = defaultdict(list)
        for i, s in [(1, "zaabc"), (2, "abc"), (4, "def"), (5, "mno")]:
            refs["I", i].append(Reading("I", i, "Test", "Test", tuple(s)))
        run = [dict(tokens=list(t), label=str(i)) for i, t in enumerate(["xabc", "abc", "xyz", "def", "moo"])]
        self.assertEqual(outer.support(run, 1, gap, refs), [])
        run[0]["tokens"] = ["z", "", "a", "b"]
        self.assertEqual(outer.support(run, 1, gap, refs), [])
        run[0]["tokens"] = ["z", "a", "b"]
        extra = outer.support(run, 1, gap, refs)
        self.assertEqual(extra, [{"label":"0", "position":1, "pairs":[("z","a")]}])
        # Reverse line order without reversing the characters inside the rows.
        self.assertEqual(outer.support(list(reversed(run)), 1, gap, refs, True), extra)
        self.assertEqual(outer.support(run, 1, gap, refs, True), [])
        self.assertFalse(outer.support(run[1:], 0, gap, refs))

    def test_frozen_panel_and_counts(self):
        data = review.load()
        self.assertEqual(len(data["cases"]), 27)
        ordinary = [r for r in data["cases"] if r["evidence"]]
        confirmed = [r for r in ordinary if r["evidence"]["extra"]]
        self.assertEqual(len(ordinary), 7)
        self.assertEqual({r["id"] for r in confirmed}, {"IM.77096", "BM.47442"})
        self.assertTrue(all(r["evidence"]["outer"][0]["pairs"] == [["a","na"]] for r in confirmed))
        self.assertTrue(all(r["label"] == "74a" and r["position"] == 75 for r in ordinary))
        combined = review.combined(data)
        self.assertEqual((len(combined["cases"]),combined["summary"]["distinct"]), (65,64))
        html = review.survey.html(combined)
        payload = json.loads(html.split('id="payload" type="application/json">')[1].split("</script>")[0])
        self.assertEqual(payload, combined)
        self.assertEqual(data["summary"]["recall"]["overall"]["confirmed"], 184)
        self.assertEqual(data["summary"]["nulls"]["empty_flags_after"], 1)
        self.assertIn("85.6%", review.report(data))

    def test_rank_and_rival_conditions(self):
        hit = dict(width=1, gap="I/78", location_rank=1, score=0.15, competitor={"score":0.2})
        hits = [hit, dict(hit, width=3), dict(hit, location_rank=2), dict(hit, gap="XI/287"),
                dict(hit, score=0.21)]
        self.assertEqual(list(review.shortlist({"signs":{"matches":hits}})),
                         [("signs",hits[3]),("signs",hits[4])])
