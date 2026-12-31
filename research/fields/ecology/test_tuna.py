import unittest
from fractions import Fraction as F
from tuna import needed


class Fish(unittest.TestCase):
    def test_change(self):
        for p in range(399):
            h = needed(776, 13860, 30+p, 476)
            self.assertLessEqual(F(776+h-1, 13860), F(30+p, 476))
            self.assertGreater(F(776+h, 13860), F(30+p, 476))
        self.assertEqual(needed(776, 13860, 30, 476), 98)

    def test_pelagic(self):
        # Sum the five family rows in the image of Table 3 independently.
        mni = [(18, 4, 2, 1, 1), (23, 16, 1, 1, 0), (52, 56, 3, 0, 0), (39, 42, 3, 0, 0)]
        nisp = [(62, 5, 2, 1, 2), (181, 35, 1, 1, 0), (716, 213, 3, 0, 0), (299, 101, 3, 0, 0)]
        self.assertEqual(list(map(sum, mni)), [26, 41, 111, 84])
        self.assertEqual(list(map(sum, nisp)), [72, 218, 932, 403])

    def test_denominators(self):
        self.assertEqual(476+13860+2264, 16600)
        self.assertEqual(398+11439+1717, 13554)
        self.assertEqual(30+776+83, 889)
        self.assertEqual(19+396+102, 517)
