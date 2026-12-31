import os
import unittest
from itertools import combinations

import numpy as np

from bypass import forest, losses, outlet, steps, summary
from reaches import catchment, walk


class Tests(unittest.TestCase):
    def test_graph(self):
        z = np.random.default_rng(16).integers(0, 12, (12, 17)).astype(float)
        a, parent = forest(os.environ["DRAINAGE"], z, 0.45)
        np.testing.assert_array_equal(a, catchment(os.environ["DRAINAGE"], z, 0.45))
        for i in range(z.size):
            self.assertIsNone(outlet(i, parent, np.zeros(z.size, bool)))
        self.assertEqual(outlet(0, [1, 2, 2], [False, True, True]), 1)
        with self.assertRaises(ValueError):
            outlet(0, [1, 0], [False, False])

    def test_routes(self):
        land = np.random.default_rng(78).random((25, 19)) > 0.19
        target = np.zeros_like(land)
        land[12, 9] = target[12, 9] = True
        expected = walk(land, target, 0.46, 5)
        got = np.full(land.size, np.inf)
        for i, d in steps(int(np.flatnonzero(target)[0]), land.ravel(), 19, 0.46, 5):
            got[i] = d
        np.testing.assert_allclose(got.reshape(land.shape), expected)

    def test_optimization(self):
        rng = np.random.default_rng(76)
        for n in range(2, 10):
            ids = list(range(n))
            weights = {frozenset([i]): 1 for i in ids}
            for _ in range(18):
                weights[
                    frozenset(rng.choice(n, rng.integers(1, n + 1), replace=False))
                ] = int(rng.integers(1, 40))
            expected = [
                max(
                    sum(value for group, value in weights.items() if group.issubset(c))
                    for c in combinations(ids, k)
                )
                for k in range(n + 1)
            ]
            for cols in (2, 3, 7):
                self.assertEqual(losses(weights, cols), expected)

    def test_shared_source(self):
        cases = {
            0: {(0, 11, 1, 1), (3, 11, 1, 4), (9, 17, 7, 8)},
            1: {(5, 17, 1, 6)},
            2: {(5, 17, 3, 6), (8, 11, 4, 4)},
        }
        m, _ = summary(cases, 10, 1, np.array([2.0, 3.0, 5.0]), 5)
        self.assertEqual(
            [
                m[k]
                for k in ["all", "one", "two", "shared", "rescued", "water", "closure"]
            ],
            [10, 3, 10, 2, 2, 5, 3.75],
        )

    def test_variation(self):
        from bypass import variability

        groups = {frozenset([1]): 3, frozenset([1, 2]): 5, frozenset([2, 3]): 1}
        losses_all = [
            sum(a for s, a in groups.items() if s.issubset(closed))
            for k in range(4)
            for closed in combinations([1, 2, 3], k)
        ]
        self.assertAlmostEqual(variability(groups), float(np.std(losses_all)))
