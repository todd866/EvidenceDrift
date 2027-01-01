import os
from pathlib import Path
import unittest
import numpy as np
from hubcontrast import points, distances, path


class Contrast(unittest.TestCase):
    def test_paths(self):
        p = path([35, 40], [38, 70])
        np.testing.assert_allclose(p[[0, -1]], [[35, 40], [38, 70]])
        self.assertGreater(p[len(p) // 2, 0], 36.5)

    def test_coverage(self):
        names, d, grid = points(Path(os.environ["HUB_DIR"]))
        graph, direct, flat, gaps = distances(d[:, 1:3], grid)
        j = d[:, 4] > 0.75
        self.assertEqual(j.sum(), 54)
        affected = j & (graph[0] > graph[1])
        self.assertEqual(
            set(names[affected]),
            {"DashtiKozy_BA", "Dzharkutan_BA", "Kashkarchi_BA", "SappaliTepe_BA"},
        )
        np.testing.assert_array_equal(affected, j & (direct[0] > direct[1]))
        np.testing.assert_allclose(
            graph[:, affected], flat[:, affected], rtol=0, atol=1e-8
        )
        self.assertLess(max((direct[0] - direct[1])[j]), 36.18)
        for z in gaps:
            self.assertEqual(z.shape, (72, 66))
            self.assertTrue((z[:, j & (d[:, 0] > 5100)] <= 0).all())
