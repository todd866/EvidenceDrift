import os
import unittest
from pathlib import Path

import numpy as np

from labelshift import PANELS, between, genotype, limits, load


class Checks(unittest.TestCase):
    def test_tables(self):
        names, p, examples = load(Path(os.environ["HUB_DIR"]))
        self.assertEqual(list(PANELS.trace(axis1=1, axis2=2)), [59985, 29591])
        for name, x, y, r, n in examples:
            self.assertLess(abs(n - 1000 * abs(genotype(x, r) - genotype(y, r))), 1)
            u, v = p[names.index(name), [0 if name == "rs9923231" else 1, 4]]
            if r:
                u, v = 1 - u, 1 - v
            self.assertLess(abs(x - u), 0.01)
            self.assertEqual(abs(y - v) > 0.03, name == "rs9923231")

    def test_variance(self):
        p = np.array([[0.45, 0.55], [0.1, 0.1], [0.05, 0.8]])
        w = np.array([0.5, 0.5])
        self.assertAlmostEqual(between(p, w)[0], 0.01)
        lo, hi = limits(p, w, 0.01)
        for q in (p, p + 0.01, p - 0.01, p + [0.01, -0.01], p + [-0.01, 0.01]):
            m = q @ w
            b = 1 - (q * (1 - q) @ w) / (m * (1 - m))
            np.testing.assert_allclose(b, between(q, w), atol=1e-14)
            self.assertTrue(((b >= lo - 1e-14) & (b <= hi + 1e-14)).all())

    def test_mixture(self):
        x, y = 0.725, 0.105
        a, b = 0.14, 0.04
        g, h = genotype(x, False), genotype(y, False)
        self.assertAlmostEqual((g * a + (1 - g) * b) - (h * a + (1 - h) * b), 0.07254)
