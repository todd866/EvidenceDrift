import unittest
from fractions import Fraction as F
import capeharvest as h


class Harvest(unittest.TestCase):
    def test_sums(self):
        self.assertEqual(h.pool(h.ROWS, 1), (673, 153, 178, 477))
        self.assertEqual(h.pool(h.ROWS, 2), (673, 153190, 104430, 371505))

    def test_budget(self):
        ds = set(h.allocations())
        self.assertEqual(len(ds), 1211)
        for d in ds:
            self.assertEqual(h.pool(h.ROWS, 1, d)[1:], h.PRINTED[0])
        gap, odds, pair, rest = zip(*(h.contrast(1, d) for d in ds))
        self.assertEqual(min(gap), F(156,178)-F(45,68))
        self.assertEqual(min(odds), F(156*23,22*45))
        self.assertTrue(min(pair) < 0 < max(pair))
        self.assertEqual(set(rest), {F(150,19)-1})

    def test_mass(self):
        self.assertGreater(h.contrast(2,(0,0,0,14400))[0], F(1,100))
        self.assertLess(h.contrast(2,(0,0,14400,0))[2], 0)
        self.assertEqual(h.contrast(2)[3], F(33794,950)-F(49750,2200))
