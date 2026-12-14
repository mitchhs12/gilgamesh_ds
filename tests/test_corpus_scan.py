"""Check indexed first-pass candidates against an exhaustive gap search."""

import json
import random
import unittest
from collections import Counter
from unittest.mock import MagicMock, patch

from scripts import corpus_scan as scan, export_atf
from scripts.gap_search import Gap, Reference
from scripts.witnesses import Reading


def reference(width, tablet="I"):
    return [Reading(tablet, 1, "L", "L", ("a", "b", "c")),
            Reading(tablet, width + 2, "R", "R", ("u", "v", "w"))]


def brute_force(ref, gaps, runs):
    for gap in gaps:
        search = ref.masked(gap)
        for i, run in enumerate(runs):
            for j in range(len(run) - gap.width - 1):
                lines = run[j:j + gap.width + 2]
                if any(sum(map(bool, r["tokens"])) < 3 for r in lines):
                    continue
                for reverse in (False, True):
                    first, last = (lines[-1], lines[0]) if reverse else (lines[0], lines[-1])
                    match = search.match(tuple(first["tokens"]), tuple(last["tokens"]))
                    if match.anchored:
                        yield (scan.gap_id(gap), i, j, reverse, match.score, match.left.witness,
                               match.right.witness)


class CorpusScanTest(unittest.TestCase):
    def test_index_matches_all_windows_and_both_orders(self):
        gaps = [Gap("I", 2, 1), Gap("II", 2, 2), Gap("III", 2, 4)]
        ref = Reference(reference(1) + reference(2, "II") + reference(4, "III"),
                        {"I": 3, "II": 4, "III": 6})
        scanner = scan.Scanner(ref, gaps)
        rng = random.Random(703)
        choices = ["a b c", "u v w", "", "X", "c X b a", "a b a b c", "d e f",
                   "u v w u v", "u v w a b c"]
        runs = [scan.norm_lines({"signs": "\n".join(rng.choices(choices, k=15))})[0]
                for _ in range(40)]
        expected = list(brute_force(ref, gaps, runs))
        self.assertEqual({(r[0], r[3]) for r in expected},
                         {(scan.gap_id(g), d) for g in gaps for d in (False, True)})
        hits = list(scanner.screen("Test", runs))
        self.assertCountEqual([(r["gap"], r["run"], r["offset"], r["reverse"], r["score"],
                                r["left_ref"], r["right_ref"]) for r in hits], expected)
        for gap in gaps:
            totals = Counter("reverse" if r[3] else "forward" for r in expected
                             if r[0] == scan.gap_id(gap))
            self.assertEqual(scanner.stats[gap], totals)

    def test_no_stitching_or_compaction(self):
        scanner = scan.Scanner(Reference(reference(1), {"I": 3}), [Gap("I", 2, 1)])
        for raw in ("a X b X c\nd e f\nu v w", "a b c\n\nu v w", "a b c\nd X f\nu v w",
                    "a b c\nd e f\ng h i\nu v w", "a b c\nd e f\na b c"):
            with self.subTest(raw=raw):
                self.assertFalse(list(scanner.screen("Test", scan.norm_lines({"signs": raw}))))
        for split in ("$ single ruling", "@reverse", "@column 2", "3. x", ""):
            atf = f"1. a-b-c\n2. d-e-f\n{split}\n3. u-v-w"
            self.assertFalse(list(scanner.screen("Test", export_atf.runs(atf))))
        hits = list(scanner.screen("Test", scan.norm_lines({"signs": "a b a b c\nd e f\nu v w u v"})))
        self.assertEqual(len(hits), 1)
        self.assertEqual((hits[0]["before"], hits[0]["after"], hits[0]["size"]), ("1", "3", [5, 3, 5]))

    def test_weak_pair_in_another_witness_is_insufficient(self):
        # A weaker witness triggers the prefilter, but the best Dice match
        # contains only isolated shared signs and cannot support a candidate.
        left = Reading("I", 1, "weak", "weak", tuple("abklmnopqrst"))
        better = Reading("I", 1, "better", "better", tuple("dcba"))
        ref = Reference([left, better, reference(1)[1]], {"I": 3})
        scanner = scan.Scanner(ref, [Gap("I", 2, 1)])
        self.assertIn(("a", "b"), scanner.postings)
        runs = scan.norm_lines({"signs": "a b c d\nd e f\nu v w"})
        self.assertFalse(list(scanner.screen("Test", runs)))

    def _scan(self, data):
        def encoded(obj):
            obj_path = MagicMock()
            obj_path.read_bytes.return_value = json.dumps(obj).encode()
            return obj_path

        def manuscript(n):
            return {"museumNumber": {"prefix": "K", "number": str(n), "suffix": "A"}}

        def edition(index, n):
            return {"textId": {"genre": "L", "category": 1.0, "index": index},
                    "manuscripts": [manuscript(n)]}

        chapters = {"I": {"lines": [{"number": {"number": n}} for n in (1, 2, 3)],
                          "manuscripts": [manuscript(1)]}}
        archive = [edition(4, 2), edition(8, 4), edition(5, 4)]
        prior = encoded({"already_known": [{"fragment_id": "K.3.A"}]})
        with (patch.object(scan.control_panel, "positives", return_value=chapters.items()),
              patch.object(scan.gap_dossier, "gaps", return_value=[Gap("I", 2, 1)]),
              patch.object(scan.witnesses, "extract_readings", return_value=reference(1)),
              patch.object(scan.gap_leads, "ENSEMBLE") as ensemble):
            ensemble.parent.__truediv__.return_value = prior
            return scan.scan(encoded(data), encoded(archive), "atf")

    def test_deduplication_exclusion_other_editions_and_order(self):
        direct = "1. a-b-c\n2. d-e-f\n3. u-v-w"
        data = [{"_id": fid, "atf": direct} for fid in
                ("K.1", "K.2.B", "K.3.A", "K.4.A", "K.5", "K.5")]
        data += [{"_id":"A", "atf":direct.replace("a-b-c", "a-b-d")},
                 {"_id":"B", "atf":"1. u-v-w\n2. d-e-f\n3. a-b-c"},
                 {"_id":"C", "atf":"1. [x x x]"}]
        result = self._scan(data)
        self.assertEqual(result["hits"], self._scan(data[::-1])["hits"])
        self.assertEqual(result["records"], 8)
        self.assertEqual(result["duplicates"], ["K.5"])
        self.assertEqual(result["excluded"], ["K.1", "K.2.B", "K.3.A"])
        self.assertEqual(result["counts"]["screened"], 5)
        self.assertEqual(result["counts"]["no_tokens"], 1)
        self.assertEqual([h["id"] for h in result["hits"]], ["K.4.A", "K.5", "A", "B"])
        self.assertEqual(result["hits"][0]["other_editions"], ["L/1/5", "L/1/8"])
        self.assertEqual((result["gaps"][0]["forward"], result["gaps"][0]["reverse"]), (3, 1))

    def test_rejects_conflicting_duplicates_and_missing_ids(self):
        for data in ([], [{"_id":"", "atf":""}], [{"_id":"K.6", "atf":"1. a"},
                                                   {"_id":"K.6", "atf":"1. b"}]):
            with self.subTest(data=data), self.assertRaises(ValueError):
                self._scan(data)
