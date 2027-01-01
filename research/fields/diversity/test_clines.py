import os
import unittest
from math import comb
from pathlib import Path

import numpy as np
from scipy.integrate import quad

from clines import agreement, counts


class Tests(unittest.TestCase):
    def test_table(self):
        a = counts(Path(os.environ["HUB_DIR"]))
        self.assertEqual(list(a.sum(axis=1)), [1349, 1308, 412, 407, 160, 12])
        self.assertEqual(sum(a[i, k] for i, k in enumerate([0, 2, 3, 1, 1])), 3631)

    def test_binomial(self):
        for n in (1, 11, 101):
            for x in (0, 0.1, 0.5, 1):
                p = 0.5 + 0.05 * x
                self.assertAlmostEqual(
                    agreement(n, -x),
                    sum(
                        comb(n, k) * p**k * (1 - p) ** (n - k)
                        for k in range(n // 2 + 1, n + 1)
                    ),
                )

    def test_mean(self):
        x, w = np.polynomial.legendre.leggauss(128)
        for n in (1001, 10001):
            self.assertAlmostEqual(
                quad(lambda u, n=n: agreement(n, u), 0, 1)[0],
                w @ agreement(n, (x + 1) / 2) / 2,
                places=10,
            )
