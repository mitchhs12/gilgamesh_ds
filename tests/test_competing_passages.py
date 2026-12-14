"""Synthetic tests of the non-Gilgamesh alternative search."""

import json
import unittest
from math import sqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.competing_passages import Competitors


def source(*streams, index=2.0, stage="Standard Babylonian"):
    manuscripts = []
    for number, _ in streams:
        parts = number.split(".")
        museum = dict(prefix="K", number=parts[0], suffix=parts[1] if len(parts) > 1 else "")
        manuscripts.append(dict(museumNumber=museum, accession="",
                                colophon={"numberOfLines": 0}, unplacedLines={"numberOfLines": 0}))
    return {"stage": stage, "name": "VI", "textId": dict(genre="L", category=1.0, index=index),
            "manuscripts": manuscripts, "signs": [s for _, s in streams]}


def load(*chapters):
    with TemporaryDirectory() as folder:
        path = Path(folder) / "chapters.json"
        path.write_text(json.dumps(chapters), encoding="utf-8")
        return Competitors(path)


LEFT = ("A", "B")
RIGHT = ("C", "D")
MATCH = "A B\nX\nC D"


class CompetitorsTest(unittest.TestCase):
    def test_blank_and_damaged_lines_retain_offsets_but_not_invented_bigrams(self):
        c = load(source(("7", "X\nA B\n\nX\nC D")))
        self.assertEqual(c.compare(LEFT, RIGHT, 2, "K.2"), {
            "score": 1.0, "work": "L/1/2", "chapter": "Standard Babylonian VI",
            "witness": "K.7", "first": 2, "last": 5})
        self.assertEqual(c.compare(LEFT, RIGHT, 1, "K.2")["score"], 0.0)
        self.assertEqual(c.compare(RIGHT, LEFT, 2, "K.2")["score"], 0.0)
        self.assertEqual(c.compare(("A", "", "B"), RIGHT, 2, "K.2")["score"], 0.0)
        for data in ("A X B\nX\nC D", "A B\nX\nC X D", "A B\nX\nC"):
            self.assertEqual(load(source(("7", data))).compare(LEFT, RIGHT, 1, "K.2")["score"], 0.0)

    def test_exclude_gilgamesh_and_own_museum_stem_including_suffixes(self):
        c = load(source(("1", MATCH), index=4, stage="Old Babylonian"), source(("2.B", MATCH)))
        for query in ("K.2", "K.2.B", "K.2.C"):
            self.assertEqual(c.compare(LEFT, RIGHT, 1, query),
                             dict(score=0, work="", chapter="", witness="", first=0, last=0))
        self.assertEqual(c.compare(LEFT, RIGHT, 1, "K.20")["witness"], "K.2.B")

    def test_never_join_streams_or_use_colophons_or_unplaced_material(self):
        chapter = source(("1", "A B\nX"), ("2", "C D"), ("3", MATCH), ("4", MATCH),
                         ("5", None), ("6", MATCH))
        chapter["manuscripts"][2]["colophon"]["numberOfLines"] = 1
        chapter["manuscripts"][3]["unplacedLines"]["numberOfLines"] = 1
        chapter["manuscripts"][5]["museumNumber"] = None
        c = load(chapter)
        self.assertFalse(c.compare(LEFT, RIGHT, 1, "K.7")["score"])
        self.assertEqual((c.stats["no_signs"], c.stats["no_id"]), (1, 1))
        c = load(source(("1", "A B\nX")), source(("1", "C D")))
        self.assertFalse(c.compare(LEFT, RIGHT, 1, "K.7")["score"])

    def test_weighted_dice_and_ties(self):
        data = "A B E\nmiddle\nC D"
        for streams in [(("5", data), ("2", data)), (("2", data), ("5", data))]:
            hit = load(source(*streams)).compare(LEFT, RIGHT, 1, "K.7")
            self.assertEqual(hit["witness"], "K.2")
            self.assertEqual(hit["score"], round(sqrt(8 / 14), 12))
        winner = load(source(("2", data), ("5", MATCH))).compare(LEFT, RIGHT, 1, "K.7")
        self.assertEqual(winner["witness"], "K.5")

    def test_invalid_width_and_inconsistent_streams_fail_closed(self):
        chapter = source(("1", MATCH))
        with self.assertRaises(ValueError):
            load(chapter).compare(LEFT, RIGHT, 0, "K.7")
        with self.assertRaises(ValueError):
            load(dict(chapter, signs=[]))
