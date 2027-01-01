import os
import unittest
from pathlib import Path

import numpy as np

from contactreach import score, sediment, switches, winners


class Check(unittest.TestCase):
    def test_sediment(self):
        a = sediment(Path(os.environ["HUB_DIR"]))
        np.testing.assert_array_equal(a[:, :, 4], [[118, 97, 112], [130, 115, 121]])

    def test_crossing(self):
        d = np.array([400, 1200, 2400])
        post = np.array([4, 3, 2])
        self.assertEqual(list(switches(post, d)), [(0, "0"), (7.5, "1"), (20, "2")])
        self.assertEqual(winners(score(post, d, 7.5)), "0+1")
        self.assertEqual(winners(score(post, d, 10, 2)), "1+2")

    def test_intervals(self):
        rng = np.random.default_rng(832)
        for _ in range(50):
            d = rng.uniform(100, 3000, 6)
            post = rng.uniform(2, 5, 6)
            cuts = list(switches(post, d))
            for t in np.arange(0.25, 40, 0.5):
                if min(abs(t - k) for k, _ in cuts) < 0.001:
                    continue
                answer = np.argmin(
                    [max(p, dist / (40 * t)) for p, dist in zip(post, d)]
                )
                self.assertEqual(str(answer), [key for k, key in cuts if k < t][-1])


class PrintCheck(unittest.TestCase):
    def test_tables(self):
        from alathar import get, infer

        ids, length, tab, pairs = get(Path(os.environ["HUB_DIR"]))
        delta = abs(tab - infer(length[:, 0]))
        self.assertTrue((delta[:, 0] < 0.0051).all())
        self.assertEqual(
            [i for i, r in zip(ids, delta) if r[1] > 0.0051], ["HPR005", "PR347"]
        )
        self.assertEqual(len(pairs), 62)

    def test_distance(self):
        from alathar import gap

        ref = np.array([[0, 0], [1, 1], [0, 2]])
        self.assertEqual(gap(np.array([0.5, 1]), ref), 0)
        self.assertAlmostEqual(gap(np.array([6.4, 1]), ref), 1)
