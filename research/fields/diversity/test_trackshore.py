import os
from pathlib import Path
import unittest
import numpy as np
from trackshore import distances, sites, ocean


class OceanTest(unittest.TestCase):
    def test_isolation(self):
        z = np.array([[0, 0, -2, 0], [-1, 0, 0, 0], [1, -3, 0, -1]])
        self.assertEqual(ocean(z, -1, 1).sum(), 1)
        self.assertEqual(ocean(z, -1, 2).sum(), 2)
        self.assertEqual(ocean(z, 0, 1).sum(), 11)

    def test_geometry(self):
        self.assertAlmostEqual(distances(0, 0, 0, 1), 111.195, places=3)
        self.assertAlmostEqual(distances(60, 0, 60, 1), 55.597, places=3)

    def test_locations(self):
        records = list(sites((Path(os.environ['HUB_DIR'])/'port84.txt').read_text()))
        np.testing.assert_allclose([r[1:] for r in records],
                                   [[37.34491, -8.85058, 78, 5], [37.04761, -8.97754, 82, 5],
                                    [49.47248, -1.84044, 80, 10]], atol=.00001)

    def test_order(self):
        lines = Path('trackshore.txt').read_text().splitlines()
        gaps = [list(map(float, s.split('km ')[1].split())) for s in lines if s.startswith('paired')]
        self.assertEqual(np.shape(gaps), (4, 7))
        self.assertGreater(np.min(gaps), 1.8)
