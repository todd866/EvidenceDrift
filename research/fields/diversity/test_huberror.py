import os
from pathlib import Path
import unittest
import numpy as np
from huberror import load, inverse, MATRICES


class Validation(unittest.TestCase):
    def test_roundtrip(self):
        src, w, obs, *_ = load(Path(os.environ["HUB_DIR"]))
        share, k = inverse(src, w, w @ src)
        np.testing.assert_allclose(share, w[:, 1], atol=1e-12)
        np.testing.assert_allclose(k[w[:, 1] > 0], src[1, 0])
        self.assertAlmostEqual(inverse(src, w, obs)[0][2], 81 / 326)

    def test_matrices(self):
        a = np.array(MATRICES)
        self.assertEqual(a.shape, (7, 4, 4))
        self.assertEqual(
            a.min(axis=(1, 2)).tolist(), [986, 928, 754, 950, 898, 790, 754]
        )
        self.assertTrue((abs(a[2] - a[6]) <= 16).all())
