import unittest
from itertools import combinations_with_replacement
from volume import band


class TestVolume(unittest.TestCase):
    def test_exhaustive(self):
        for values in combinations_with_replacement(range(6),4):
            for k in range(8):
                lo,hi=band(values,k)
                for b in range(9):
                    self.assertEqual(all((v>=k)==(v>=b) for v in values),
                                     lo<=b and (hi is None or b<=hi))

    def test_boundary(self):
        self.assertEqual(band([215,270,224,268]),(225,268))
        self.assertEqual(band([239,240]),(240,240))
        with self.assertRaises(ValueError):
            band([])
