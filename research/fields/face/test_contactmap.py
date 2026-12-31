import unittest
import numpy as np
from contactmap import profile, select, smooth


class ContactMap(unittest.TestCase):
    def test_derivative(self):
        rng = np.random.default_rng(744)
        for area in (0.25, 2.0):
            for _ in range(25):
                gaps = rng.uniform(-6, 9, 65)
                delta = rng.random(65)
                c, _, grad = profile(gaps, area)
                new = profile(gaps - 1e-6 * delta, area)[0]
                np.testing.assert_allclose((c - new) / 1e-6, grad @ delta, atol=2e-6)
                self.assertTrue(np.all(grad.sum(1) <= 1 + 1e-10))

    def test_ties(self):
        x = np.array([5, 4, 4, 4, 2])
        np.testing.assert_allclose(select(x, 0.5), [1, 0.5, 0.5, 0.5, 0])
        np.testing.assert_allclose(select(x * 0, 0.2), [0.2] * 5)

    def test_spared(self):
        c, _, grad = profile(np.array([-30.0, 0]), 100.0)
        self.assertTrue(np.all(c == 0) and np.all(grad == 0))

    def test_smoothing(self):
        xy = np.array([[-1.0, 0.0], [1.0, 0.0]])
        records = [(None, np.array([1.0, 0.0]), xy), (None, np.array([0.0, 1.0]), xy)]
        np.testing.assert_allclose(smooth(records, xy), [0.5, 0.5])
