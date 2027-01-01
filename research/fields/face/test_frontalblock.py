import unittest
import numpy as np
from frontalblock import dosage, tail, chi2


class Scores(unittest.TestCase):
    def test_diploid(self):
        np.testing.assert_array_equal(
            dosage({"a": {"p": b"00011011"}}, "a", "p"), [0, 1, 1, 2]
        )

    def test_geometry(self):
        x = np.array([2.0, 3.0, 1.0])
        y = np.array([-2.0, 4.0, 5.0])
        a, b = map(np.linalg.norm, (x, y))
        for r in (0, 0.25, 0.8):
            direct = chi2.sf(np.sum((y - r * x) ** 2) / (1 - r**2), 3)
            np.testing.assert_allclose(
                tail(a, b, r, x @ y / (a * b), 3), direct, rtol=1e-12, atol=0
            )
            self.assertGreaterEqual(tail(a, b, r, 1, 3), direct * (1 - 1e-12))
        with self.assertRaises(AssertionError):
            tail(a, b, 1, 1, 3)

    def test_gaussian_reference(self):
        # Conditional on an arbitrary fixed lead vector under the assumed null.
        rng = np.random.default_rng(59)
        d = 38
        x = np.ones(d) * 13.15 / np.sqrt(d)
        for r in (0.02, 0.42, 0.82):
            y = r * x + np.sqrt(1 - r**2) * rng.normal(size=(20000, d))
            b = np.linalg.norm(y, axis=1)
            angle = (y @ x) / (b * np.linalg.norm(x))
            q = (
                (b - r * np.linalg.norm(x)) ** 2
                + 2 * r * np.linalg.norm(x) * b * (1 - angle)
            ) / (1 - r * r)
            rate = np.mean(q > chi2.isf(0.05, d))
            self.assertLess(abs(rate - 0.05), 0.006)
