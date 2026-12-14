"""Small synthetic checks for supervised contrastive projection."""

import unittest
from importlib.util import find_spec

if find_spec("numpy"):
    import numpy as np
    from scripts import contrastive as ct
    from scripts.context_model import ContextModel


@unittest.skipUnless(find_spec("numpy"), "install NumPy for contrastive projection")
class ContrastiveTest(unittest.TestCase):
    def test_gradient_against_central_differences(self):
        rng = np.random.default_rng(8)
        x, w = rng.normal(size=(7, 3)), rng.normal(size=(3, 2))
        labels = np.array([1, 1, 1, 1, 0, 0, 0])
        groups = np.array([1, 1, 2, 3, 4, 4, 5])
        _, gradient = ct.objective(x, w, labels, groups)
        numerical = np.zeros_like(w)
        for ij in np.ndindex(w.shape):
            step = np.zeros_like(w)
            step[ij] = 1e-6
            plus, minus = (ct.objective(x, w + d, labels, groups)[0] for d in (step, -step))
            numerical[ij] = (plus - minus) / 2e-6
        np.testing.assert_allclose(gradient, numerical, rtol=1e-5, atol=1e-7)

    def test_denominator_omits_the_entire_anchor_group(self):
        # Identical vectors give uniform probabilities over the allowed partners.
        labels = np.array([1, 1, 1, 0, 0])
        groups = np.array([1, 1, 2, 3, 4])
        for x in (np.ones((5, 2)), np.zeros((5, 2))):
            loss, grad = ct.objective(x, np.eye(2), labels, groups)
            self.assertAlmostEqual(loss, np.log([3, 3, 4, 4, 4]).mean())
            np.testing.assert_allclose(grad, 0, atol=1e-12)
        with self.assertRaises(ValueError):
            ct.objective(x, np.eye(2), labels, np.array([1, 1, 1, 2, 3]))

    def test_batches_cover_two_groups_in_each_class_even_with_rare_groups(self):
        rng = np.random.default_rng(23)
        groups = np.array(["a"] * 999 + ["b", "c", "d"])
        classes = (np.arange(1000), np.arange(1000, 1002))
        for _ in range(10):
            batch = ct._batch(rng, classes, groups)
            self.assertEqual(len(batch), ct.BATCH)
            for indices in classes:
                part = batch[np.isin(batch, indices)]
                self.assertEqual(len(part), ct.BATCH // 2)
                self.assertEqual(len(set(groups[part])), 2)

    def test_fixed_seeds_train_against_the_same_initialization(self):
        p, n = [("a", "t")] * 2, [("b", "t")] * 2
        model = ContextModel(p, n, representation="pooled")
        x = model.transform(p + n)
        labels, groups = np.array([True, True, False, False]), np.arange(4)

        def fit(steps):
            return ct.Projector(x, labels, groups, seeds=(1, 3), steps=steps)

        proj = fit(16)
        before, after = proj.predict(x)
        np.testing.assert_allclose(fit(16).predict(x), (before, after))
        np.testing.assert_allclose(fit(0).predict(x), (before, before))
        self.assertTrue(np.all(after[labels] > before[labels]))
        self.assertTrue(np.all(after[~labels] < before[~labels]))
        unknown = model.transform([("unseen",), ("",), ()])
        np.testing.assert_array_equal(proj.predict(unknown), np.zeros((2, 3)))
        np.testing.assert_allclose(proj.predict(x[::-1]), (before[::-1], after[::-1]))

    def test_invalid_group_splits(self):
        for groups in (["a", "a", "c", "d"], ["a", "b", "c", "c"], ["a", "b", "b", "d"]):
            with self.subTest(groups=groups), self.assertRaises(ValueError):
                ct.Projector(np.eye(4), [True, True, False, False], groups, steps=0)
