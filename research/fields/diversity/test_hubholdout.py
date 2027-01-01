import os, unittest
from pathlib import Path
import numpy as np
from hubholdout import center, load, transfer
from oahub import read, travel


class Holdout(unittest.TestCase):
    def test_no_outcome_leak(self):
        b = np.repeat(np.arange(4), 4)
        rng = np.random.default_rng(42)
        x = center(rng.normal(size=(16, 4)), b)
        y = center(rng.normal(size=16), b)
        p = transfer(y, x, b)
        np.testing.assert_allclose(center(p, b), p, atol=1e-10)
        y[b == 3] *= -12
        np.testing.assert_allclose(p[b == 3], transfer(y, x, b)[b == 3])

    def test_transfer(self):
        age, g, y, d, n, c = load(Path(os.environ["HUB_DIR"]))
        b = np.digitize(age, [5001, 10001, 20001])
        self.assertEqual(np.bincount(b).tolist(), [26, 17, 5, 6])
        z = center(y, b)
        np.testing.assert_allclose(z[:, 0], z[:, 3] + z[:, 5] + z[:, 6], atol=1e-12)
        x = center(d, b)
        pred = transfer(z[:, 0], x, b)
        for j in range(4):
            h = b == j
            slope = max(0, np.dot(x[~h, 0], z[~h, 0]) / np.dot(x[~h, 0], x[~h, 0]))
            np.testing.assert_allclose(pred[h, 1], x[h, 0] * slope)
            self.assertEqual(bool(np.dot(x[h, 0], z[h, 0]) < 0), j == 3)

    def test_added_cell(self):
        grid = read(Path(os.environ["HUB_DIR"]))[2]
        p = np.array([[51.23, 39.3]])
        a, x, _ = travel(p, grid, -80, 5)
        b, y, _ = travel(p, grid, -80, 5, extra=p)
        self.assertEqual(len(a) + 1, len(b))
        self.assertEqual(y.min(), 0)
        np.testing.assert_array_equal(x, y[1:])
