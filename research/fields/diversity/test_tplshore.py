import unittest
from pathlib import Path
import numpy as np
from tplshore import nearest, distances, LAT, LON


class Cave(unittest.TestCase):
    def test_isolated_basin(self):
        z = np.array([[-2, 1, 1], [1, -3, 1], [1, 1, -4]])
        d = np.arange(9).reshape(3, 3)
        self.assertEqual(nearest(z, d, -1, 1), (2, 2))
        self.assertEqual(nearest(z, d, -1, 2), (0, 0))

    def test_location(self):
        self.assertAlmostEqual(LAT, 20.20872, places=5)
        self.assertAlmostEqual(LON, 103.40978, places=5)
        self.assertAlmostEqual(distances(LAT, LON, 19.6062, 105.8188), 260.61, delta=.02)

    def test_crosswalk(self):
        out = Path('tplshore.txt').read_text()
        self.assertIn('TPL-74 84 15 US-ESR teeth 1', out)
        self.assertIn('TPL-73 67 14 US teeth 2', out)
        self.assertIn('TPL-74 71 15 US teeth 1', out)
        self.assertIn('min centre max 20 38 56', out)
