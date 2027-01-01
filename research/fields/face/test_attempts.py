import unittest
import numpy as np
from attempts import dyadic, fit, ml


class Checks(unittest.TestCase):
    def test_overlap(self):
        ids = np.array([[0, 1], [1, 0], [1, 2], [4, 3], [2, 1]])
        s = np.array([1.0, 2.0, -3.0, 5.0, 4.0])
        brute = sum(
            x * y for a, x in zip(ids, s) for b, y in zip(ids, s) if set(a) & set(b)
        )
        self.assertAlmostEqual(dyadic(s, ids), brute)

    def test_weights(self):
        x = np.column_stack([np.ones(5), np.arange(5)])
        n = np.array([3, 5, 0, 9, 2])
        k = np.array([2, 4, 0, 1, 1])
        ids = np.arange(10).reshape(-1, 2)
        b, se, _ = fit(x, k / np.maximum(n, 1), n, ids)
        y = np.concatenate([np.arange(t) < u for t, u in zip(n, k)])
        b2, se2, _ = fit(
            np.repeat(x, n, axis=0), y, np.ones(sum(n)), np.repeat(ids, n, axis=0)
        )
        self.assertAlmostEqual(b, b2)
        self.assertAlmostEqual(se, se2)

    def test_no_repeats(self):
        x = np.column_stack([np.ones(6), np.arange(6)])
        y = np.array([0.0, 2.0, 3.0, 1.0, 0.0, 5.0])
        v = np.linalg.lstsq(x, y, rcond=None)[0]
        b, se = ml(x, y, [np.arange(6), np.arange(6)])
        self.assertAlmostEqual(b, v[1])
        self.assertAlmostEqual(
            se, np.sqrt(np.mean((y - x @ v) ** 2) * np.linalg.inv(x.T @ x)[1, 1])
        )
