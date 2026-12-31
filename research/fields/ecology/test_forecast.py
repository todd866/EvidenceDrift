import os
import unittest
from itertools import product
from pathlib import Path

import numpy as np

from forecast import arrays, groups, predict, source


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.prior = source(Path(os.environ["MATJES"]))
        cls.y, cls.t, cls.b = arrays(cls.rows)

    def test_calendar(self):
        for lo, hi in product([3386, 5480], [6395, 7689]):
            for edge in ["lo", "hi"]:
                a = np.array([getattr(r, edge) for r in self.rows])
                np.testing.assert_array_equal(groups(a, self.prior, lo, hi), self.b)
        self.assertEqual(sum(groups(self.t, self.prior, 6000, 7300) != self.b), 1)

    def test_independent(self):
        for method in ("group", "mean", "near", "linear"):
            train = np.ones(8, dtype=bool)
            ref = predict(self.y, self.t, self.b, method, train)
            for i in range(8):
                y = self.y.copy()
                y[i] += 100
                np.testing.assert_allclose(
                    predict(y, self.t, self.b, method, train)[i], ref[i]
                )

    def test_scores(self):
        # Deleted mean via full sum, separately by branch
        out = []
        for i, k in enumerate(self.b):
            g = self.y[self.b == k]
            out.append((g.sum(0) - self.y[i]) / (len(g) - 1))
        p = predict(
            self.y, self.t, groups(self.t, self.prior), "group", np.ones(8, dtype=bool)
        )
        np.testing.assert_allclose(out, p)
        self.assertEqual(round(float(np.mean(np.hypot(*(p - self.y).T))), 3), 1.273)
