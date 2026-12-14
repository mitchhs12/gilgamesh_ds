"""End-to-end and synthetic checks for the blinded passage rediscovery study."""

import unittest
from collections import Counter, defaultdict
from dataclasses import replace
from unittest.mock import patch

from scripts import rediscover as rd
from scripts.gap_search import Gap, Reference
from scripts.rediscovery_data import Passage
from scripts.witnesses import Reading


LEFT = ("away", "a", "", "b", "c")
RIGHT = ("r", "", "s", "t", "far")
TARGET = Passage("I", 2, "query", "held", (LEFT, ("u", "v", "w"), ("x", "y", "z"), RIGHT))


def decoys(chapter, count=50):
    return [Passage(chapter, 4*i + 1, f"{chapter}{i}", chapter,
                    ((f"l{i}", "p", "", "q", "h"), *TARGET.lines[1:-1],
                     (f"r{i}", "", "j", "k", "m"))) for i in range(count)]


def reference(extra=()):
    rows = [Reading("I", i, "copy", "train", tokens)
            for i, tokens in [(1, LEFT), (2, LEFT), (5, RIGHT), (6, RIGHT)]]
    return Reference(rows + list(extra), {"I": 6})


class RediscoveryTest(unittest.TestCase):
    def test_disjoint_selection_and_assignments_are_reproducible(self):
        passages = rd.data.positives()
        selected = list(rd.disjoint(passages))
        self.assertEqual(selected, list(rd.disjoint(reversed(passages))))
        self.assertEqual(rd.assignments(selected), rd.assignments(selected[::-1]))
        occupied = defaultdict(set)
        for p in selected:
            used = occupied[p.chapter, p.width]
            interval = set(range(p.start, p.start + len(p.lines)))
            self.assertTrue(used.isdisjoint(interval))
            used.update(interval)
        self.assertEqual(Counter(p.width for p in selected), {1: 541, 2: 375})

    def test_absent_pool_replaces_only_the_true_passage_with_an_epic_decoy(self):
        wrong, others = decoys("II"), decoys("control")
        far = replace(wrong[0], start=900, lines=(("very",) * 20, *TARGET.lines[1:]))
        present, absent = rd.pools(TARGET, [far, *wrong, TARGET], others)
        for pool in (present, absent):
            self.assertEqual(len(pool), 100)
            self.assertEqual(len(set(pool)), 100)
            self.assertEqual(set(pool) & set(others), set(others))
            self.assertNotIn(far, pool)
        self.assertEqual(set(present) - set(absent), {TARGET})
        self.assertEqual(len(set(present) & set(wrong)), 49)
        self.assertEqual(set(absent), set(wrong + others))
        with self.assertRaises(ValueError):
            rd.pools(TARGET, [TARGET, *wrong[:-1]], others)
        with self.assertRaises(ValueError):
            rd.pools(TARGET, [TARGET, *wrong], others[:-1])

    def test_trial_is_invariant_to_candidate_interiors_and_all_masked_copies(self):
        wrong, others = decoys("II"), decoys("control")

        def evaluate(ref, target):
            return rd.trial(ref, target, [target, *wrong], others, fold=0)

        original = evaluate(reference(), TARGET)
        self.assertEqual(original["display_start"], 3)
        self.assertEqual(original["width"], 2)
        self.assertEqual(original["candidate_rank"], 1)
        self.assertEqual(original["position_rank"], 1)
        self.assertEqual(original["tablet_rank"], 1)
        self.assertIsNone(original["reversed_rank"])
        self.assertEqual(original["flag"], "true")
        self.assertFalse(original["empty_flag"])
        self.assertTrue(original["joint_top10"])

        # Unmasked lines would let start positions 2 and 4 tie with 3. A
        # second copy also contains every term in the first impostor.
        extra = [Reading("I", i, name, "train", tokens)
                 for name, left, right in [("X", LEFT, RIGHT), ("Y", wrong[0].lines[0], wrong[0].lines[-1])]
                 for i, tokens in [(3, left), (4, right)]]
        altered = replace(TARGET, lines=(LEFT, RIGHT, LEFT, RIGHT))
        self.assertEqual(original["indexed_interior_rows_before_mask"], 0)
        self.assertEqual(evaluate(reference(extra), altered), dict(original, indexed_interior_rows_before_mask=2))

    def test_scoring_ignores_source_ids_and_decoy_order(self):
        wrong, others = decoys("II"), decoys("control")
        initial = rd.trial(reference(), TARGET, [TARGET, *wrong], others, 0)
        renamed = replace(TARGET, witness="an unrelated ID", group="new group")
        result = rd.trial(reference(), renamed, [*wrong[::-1], renamed], others[::-1], 0)
        self.assertEqual(result, dict(initial, witness=renamed.witness, group=renamed.group,
                                      flag_witness=renamed.witness))
        # A matching impostor must trigger abstention when both are present,
        # and a false alarm when the genuine item is removed.
        duplicate = replace(others[0], lines=TARGET.lines)
        tied = rd.trial(reference(), TARGET, [TARGET, *wrong], [duplicate, *others[1:]], 0)
        self.assertEqual(tied["candidate_rank"], 2)
        self.assertEqual(tied["flag"], "none")
        self.assertTrue(tied["empty_flag"])
        self.assertEqual(tied["empty_source"], "control")

    def test_sparse_clipping_uses_nearest_three_tokens_and_preserves_breaks(self):
        search = reference().masked(Gap("I", 3, 2))
        reduced = rd.clipped(search, TARGET)
        self.assertEqual(reduced.before, ("a", "", "b", "c"))
        self.assertEqual(reduced.after, ("r", "", "s", "t"))
        self.assertEqual(reduced.matched, search.match(reduced.before, reduced.after))
        self.assertLess(reduced.ordered, rd.compare(search, LEFT, RIGHT).ordered)

    def test_frozen_replay_excludes_every_held_group_across_both_widths(self):
        original = rd.trial
        in_reference, held, predicted = {}, defaultdict(set), {}

        def audit(ref, target, epic, controls, fold):
            if fold not in in_reference:
                in_reference[fold] = {r.group for rows in ref.by_location.values() for r, _ in rows}
            self.assertIn(target, epic)
            self.assertTrue(all(p.width == target.width for p in epic + controls))
            held[fold].update(p.group for p in epic + controls)
            self.assertEqual(predicted.setdefault(target.group, fold), fold)
            return original(ref, target, epic, controls, fold)

        with patch.object(rd, "trial", new=audit):
            cases = rd.run()
        self.assertEqual(set(in_reference), set(range(rd.FOLDS)))
        for fold, groups in in_reference.items():
            self.assertTrue(groups.isdisjoint(held[fold]))
        for width, expected in [(1, (541, 271, 190, 124, 1, 3, 122)), (2, (375, 186, 138, 91, 0, 2, 90))]:
            rows = [r for r in cases if r["width"] == width]
            self.assertEqual((len(rows), sum(r["supported_edges"] == 2 for r in rows),
                              sum(r["joint_top10"] for r in rows), sum(r["flag"] == "true" for r in rows),
                              sum(r["flag"] == "false" for r in rows), sum(r["empty_flag"] for r in rows),
                              sum(r["thin_joint_top10"] for r in rows)), expected)
            for r in rows:
                if r["supported_edges"] < 2:
                    self.assertIsNone(r["candidate_rank"])
                    self.assertIsNone(r["position_rank"])
                    self.assertFalse(r["joint_top10"] or r["thin_joint_top10"] or r["empty_flag"])
