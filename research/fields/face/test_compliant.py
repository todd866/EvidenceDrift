"""Independent root checks for the contact calculation."""

import unittest

import numpy as np
from scipy.optimize import brentq

from compliant import BUDGET, arrest, compare


class TestArrest(unittest.TestCase):
    def test_force_transfer(self):
        for gap, expected in ((5.0, (5.0, 5.0)), (1.0, (4.0, 7.0))):
            a, f, _ = arrest(np.array([gap]), 1.0, 1.0, np.array([25.0]))
            np.testing.assert_allclose([a[0], f[0]], expected)

    def test_threshold(self):
        # Before the change the eye would engage first. Moving the bone
        # spring ahead permits exact arrest at the lowest energy.
        a, b, _, _, c, d = compare(np.array([1.0]), np.array([6.0]), 1.0, 100.0, True)
        self.assertEqual((c, d), (0.0, 25.0))
        self.assertTrue(a[0] > 0 and b[0] == 0 and b[1] > 0)

    def test_roots(self):
        rng = np.random.default_rng(42)
        for size in (0, 1, 7, 30, 120):
            for _ in range(10):
                gaps = rng.uniform(-15, 15, size)
                area = rng.uniform(0.25, 8, size)
                k = rng.uniform(20, 400)
                a, f, t = arrest(gaps, area, k, BUDGET)

                def energy(x, gaps=gaps, area=area, k=k):
                    return area @ np.maximum(0.0, x - gaps) ** 2 + k * max(0.0, x) ** 2

                ref = np.array(
                    [
                        brentq(lambda x, e=e, energy=energy: energy(x) - e, -20, 40)
                        for e in BUDGET
                    ]
                )
                np.testing.assert_allclose(t, ref, atol=1e-8)
                np.testing.assert_allclose(a, np.maximum(ref, 0.0), atol=1e-8)
                np.testing.assert_allclose(
                    f, np.maximum(ref[:, None] - gaps, 0.0) @ area + k * a, atol=1e-8
                )


if __name__ == "__main__":
    unittest.main()
