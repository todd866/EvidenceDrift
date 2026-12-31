from itertools import combinations_with_replacement
from statistics import mean, stdev
import unittest
from preference import bound


class Threshold(unittest.TestCase):
    def test_realizable(self):
        for n in range(2,8):
            for xs in combinations_with_replacement(range(6), n):
                for cut in (1, 3, 5):
                    self.assertFalse(bound(n,sum(x<cut for x in xs),cut,
                                           f"{mean(xs):.1f}",f"{stdev(xs):.2f}")[1])

    def test_precision(self):
        self.assertFalse(bound(10,5,65,"66","0.6")[1])
        self.assertTrue(bound(10,5,65,"66.0","0.6")[1])
        self.assertTrue(bound(5,5,65,"66.0","10")[1])
        self.assertTrue(bound(41,16,65,"68.0","2.06")[1])
        self.assertTrue(bound(56,12,65,"72.4","1.76")[1])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            bound(5,6,65,"66","1")
