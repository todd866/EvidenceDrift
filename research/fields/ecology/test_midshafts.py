"""Cross-check the integer allocation counts using SciPy distributions."""

import unittest
import numpy as np
from scipy.stats import hypergeom, nchypergeom_fisher
from midshafts import ROWS, denominator, frequencies


class Check(unittest.TestCase):
    def test_strata(self):
        rows = [denominator(r) for r in ROWS]
        self.assertEqual([sum(v) for v in zip(*rows)], [465, 268, 99])
        f = frequencies(rows)
        for factor in [1.0, 0.538485, 0.4]:
            p = np.array([1.0])
            for n, m, t in rows:
                dist = (
                    hypergeom(n, m, t)
                    if factor == 1
                    else nchypergeom_fisher(n, m, t, factor)
                )
                p = np.convolve(p, dist.pmf(np.arange(t + 1)))
            w = np.array([v * factor**k for k, v in enumerate(f)])
            np.testing.assert_allclose(p, w / w.sum(), atol=1e-12)
            if factor == 1:
                self.assertEqual(np.searchsorted(p.cumsum(), 0.05), 49)
            if factor == 0.538485:
                self.assertAlmostEqual(p[:39].sum(), 0.05, places=5)
