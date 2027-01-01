from pathlib import Path
import os
import unittest
import numpy as np
from tractgap import tables, upper


class TestBounds(unittest.TestCase):
    def test_ceiling(self):
        for removed in range(13):
            for lost in range(min(7, removed)+1):
                self.assertLessEqual((7-lost)/(100-removed), upper(.07, removed/100)+1e-12)
        with self.assertRaises(ValueError):
            upper(1, 1)

    def test_supplement(self):
        weights, records = tables(Path(os.environ['HUB_DIR']))
        self.assertEqual(weights[1, 4], 115770653)
        for i, name in enumerate(['Zlatý kůň', 'Ranis13']):
            f, aa, x = records[name]
            self.assertAlmostEqual(x[:, 4][x[:, 4] > 12].sum(), aa[2], delta=.05)
            self.assertAlmostEqual(x[:, 4].sum(), aa[3], delta=.15)
            self.assertGreater((f[4]-.5)*1e6*(1-f[1]/100-.0005)/weights[i].sum(), .88)
            self.assertTrue(np.all(x[:, 4] > 4))
