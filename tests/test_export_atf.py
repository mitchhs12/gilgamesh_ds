"""Exercise the conservative export filter without contacting eBL."""

from collections import Counter
import unittest

from scripts import assemble, export_atf, witnesses


class ExportAtfTest(unittest.TestCase):
    def test_markup_does_not_create_or_join_readings(self):
        for damaged in ("x", "X", "14", "x₂", "...", "e#", "ku?", "DU₃!", "ma*",
                        "šim@v", "ka/ku", "l[i]", "[a]t", "[n]a", "t[i? ...]",
                        "[an [ba na] za]", "<ma na>", "<<ku>>", "(la)", "⸢na⸣",
                        "{d}", "|AB.GAL|", "°erased°", "($blank line$)"):
            with self.subTest(damaged=damaged):
                self.assertEqual(export_atf._tokens(f"GIŠ-{damaged}-šu₂"), ["GIŠ", "", "šu₂"])
        self.assertEqual(export_atf._tokens("[m]a-ti ina lib₃-b[i ...]"), ["ti", "ina", "lib₃"])
        self.assertEqual(export_atf._tokens("a-na <[na>] ša"), [])

    def test_determinatives_dot_boundaries_and_language(self):
        self.assertEqual(export_atf._tokens("{d#}UTU a-na {d}AMAR.UTU ku-r[u-ub]"),
                         ["UTU", "a", "na", "", "AMAR", "", "UTU", "ku"])
        self.assertEqual(export_atf._tokens("NIBRU{ki} %n restored text %sb ša₂-ma"),
                         ["NIBRU", "", "ša₂", "ma"])
        self.assertEqual(export_atf._tokens("[GU₄ AN]ŠE.KUR.RA n[a ...]"), ["KUR", "", "RA"])

    def test_runs_preserve_offsets_without_crossing_structures(self):
        atf = ("@obverse?\n@column 1'\n1'. a-na\n// cf. F K.7 1\n2'. [x x]\n"
               "#note: not a sign\n#tr.en: translated\n3'. ŠU\n$ single ruling\n4'. ma\n"
               "5. na\n7. ki\n@column 2'\n8. ma\n\n9. ta\n@reverse\n10. ba")
        runs = export_atf.runs(atf)
        self.assertEqual(list(map(len, runs)), [3, 1, 1, 1, 1, 1, 1])
        self.assertEqual(runs[0][1], {"label": "obverse? column 1' 2'", "tokens": []})
        self.assertEqual(runs[4][0]["label"], "obverse? column 2' 8")
        self.assertEqual(runs[-1][0], {"label": "reverse 10", "tokens": ["ba"]})
        self.assertEqual(export_atf.runs(""), [])
        for raw in ("1a. text", "$ broken", "@seal", "a+2. word", "unknown", "2-4. ..."):
            with self.subTest(raw=raw):
                self.assertEqual(len(export_atf.runs(f"1. a\n{raw}\n2. na")), 2)

    def test_saved_witness_audit(self):
        # Reconstitute ATF content from the saved typed words. On this snapshot
        # the narrow filter can miss signs but never adds a sign or adjacent pair.
        total = exact = retained = 0
        for name in assemble.SB_TABLETS:
            data = assemble.load_chapter("Standard Babylonian", name)
            for line in data["lines"]:
                for variant in line["variants"]:
                    for item in variant["manuscripts"]:
                        words = item["line"]["content"]
                        expected = witnesses._tokens(words)
                        actual = tuple(export_atf._tokens(" ".join(w["value"] for w in words)))
                        self.assertFalse(Counter(filter(bool, actual)) - Counter(expected))
                        pairs = Counter((a, b) for a, b in zip(actual, actual[1:]) if a and b)
                        self.assertFalse(pairs - Counter(zip(expected, expected[1:])))
                        total += 1
                        exact += actual == expected
                        retained += sum(map(bool, actual))
        self.assertEqual((total, exact, retained), (5467, 5303, 26381))
