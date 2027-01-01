import os
from pathlib import Path
import unittest
import numpy as np
from hublink import SIZES, counts, inputs
from linkscore import comparisons, score, resample


class Check(unittest.TestCase):
    def test_diploid(self):
        g = np.zeros((2, 2 * sum(SIZES)), int)
        g[0, ::2] = 1
        g[1, :2] = 1
        x = counts(g)
        np.testing.assert_allclose(x[9], [0.25, 0.25, 0.25, 0.5])
        np.testing.assert_allclose(x[0], [1.25, 0.25, 0.25, 1.5])

    def test_exact(self):
        sh = inputs(Path(os.environ["HUB_DIR"]))[1]
        a = np.zeros((1, 15, 3))
        a[0, :2, 2] = 0.57
        a[0, 3:7] = [
            [0.62, 0.57, 0.57],
            [0.57, 0.65, 0.57],
            [0.44, 0.44, 0.44],
            [0.44, 0.44, 0.44],
        ]
        for i in range(2):
            src = a[0, [3, 5, 4]].copy()
            src[0, 0] -= 0.01 * i
            a[0, 7 + 4 * i : 11 + 4 * i] = sh @ src
        for method in ("known", "proxy", "basal", "givenB"):
            k, w = score(a, sh, method)
            np.testing.assert_allclose(w[0], np.tile(sh[:, 0], 2))
            d, ok = comparisons(k, w)
            np.testing.assert_allclose(d, 0.01)
            self.assertTrue(ok.all())

    def test_joint(self):
        a = np.arange(4 * 15 * 4).reshape(4, 15, 4)
        b = resample(a, 4, 50, 123)
        np.testing.assert_equal(b[:, :, 1] - b[:, :, 0], np.full((50, 15), 4))
