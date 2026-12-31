from itertools import product
import unittest
from giantprey import limits


class Prey(unittest.TestCase):
    def test_subsets(self):
        for n in range(7):
            for subset in range(n+1):
                seen = {}
                for state in product(range(4), repeat=n):
                    key = (sum(x & 1 for x in state),sum(x >> 1 for x in state))
                    seen.setdefault(key,set()).add(sum(x != 0 for x in state[:subset]))
                for (cut,percussion),counts in seen.items():
                    lo,hi = limits(n,cut,percussion,subset)
                    self.assertEqual(counts,set(range(lo,hi+1)))

    def test_two_denominators(self):
        for early, middle in product(range(2,5),range(13,24)):
            self.assertGreater(early*60, middle*4)
            self.assertLess(early*484, middle*151)
        self.assertGreater(4*484,12*151)

    def test_named(self):
        self.assertEqual(limits(4,2,2,3),(1,3))
        self.assertEqual(limits(60,13,10,16),(0,16))
