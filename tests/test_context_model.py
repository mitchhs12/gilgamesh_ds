"""Synthetic checks for context embeddings, without reading a study panel."""

import unittest
from importlib.util import find_spec

if find_spec("numpy"):
    import numpy as np
    from scripts.context_model import ContextModel, _embeddings, _neighbors


@unittest.skipUnless(find_spec("numpy"), "install NumPy for the context model")
class ContextModelTest(unittest.TestCase):
    def test_window_and_breaks(self):
        pairs = list(_neighbors([0, 1, 2, 3, None, 4, None, None, 5, 6]))
        self.assertEqual(pairs, [(0, 1, 1), (1, 2, 1), (0, 2, 0.5),
                                 (2, 3, 1), (1, 3, 0.5), (5, 6, 1)])
        # Neither side of a break supplies context for the other.
        np.testing.assert_array_equal(_embeddings([[0, None, 1]], 2), np.eye(2))

    def test_identity_residual_and_positive_pmi(self):
        # 0 and 1 co-occur, while 2 appears alone.
        vectors = _embeddings([[0, 1], [2]], 3)
        scale = 1 / np.sqrt(5)
        np.testing.assert_allclose(vectors, [[2 * scale, scale, 0], [scale, 2 * scale, 0], [0, 0, 1]])

    def test_context_can_distinguish_identical_bags(self):
        a, b = ("a", "b", "c"), ("a", "c", "b")
        model = ContextModel([a], [b])
        margins = model.predict([a, b])
        self.assertGreater(margins[0], 0)
        self.assertLess(margins[1], 0)
        # A fully separated bag has no neighboring interactions.
        separated = [("a", "", "b", "", "c"), ("a", "", "c", "", "b")]
        np.testing.assert_allclose(model.predict(separated), 0, atol=1e-12)

    def test_unknowns_are_boundaries_and_do_not_update_training(self):
        training = [("GIŠ", "ša", "ta")], [("ša", "ta", "mi")]
        model = ContextModel(*training)
        first = model.predict([("GIŠ", "ša", "ta")])
        queries = [("GIŠ", "", "ša"), ("GIŠ", "new", "ša"), ("new",), ("",), ()]
        scores = model.predict(queries)
        self.assertEqual(scores.shape, (5,))
        self.assertEqual(scores[0], scores[1])
        np.testing.assert_array_equal(scores[2:], np.zeros(3))
        self.assertEqual(model.predict([]).shape, (0,))
        np.testing.assert_allclose(first, model.predict([("GIŠ", "ša", "ta")]))
        np.testing.assert_allclose(scores[::-1], ContextModel(*training).predict(queries[::-1]))

    def test_class_balance_and_invalid_training(self):
        model = ContextModel([("a",)], [("b",)] * 5)
        np.testing.assert_allclose(model.predict([("a",), ("b",)]), [0.75, -0.75])
        for pos, neg in [([], [("b",)]), ([("a",)], []), ([("",)], [()])]:
            with self.assertRaises(ValueError):
                ContextModel(pos, neg)
