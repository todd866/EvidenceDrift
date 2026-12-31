from fractions import Fraction as F
import unittest
from paired import counts,completions


class Paired(unittest.TestCase):
    def test_precision(self):
        with self.assertRaises(ValueError):
            counts(121,['14.1%'])
        self.assertEqual(counts(40,['42.5%']),[17])
        with self.assertRaises(ValueError):
            counts(4000,['50.0%'])

    def test_all(self):
        strata=[(40,17,21),(125,13,30),(584,91,118)]
        rows=list(completions(strata,39))
        self.assertEqual(len(set(rows)),252)
        for row in rows:
            self.assertEqual(sum(row[:3]),39)
            for x,(n,h,u) in zip(row,strata):
                self.assertGreaterEqual(min(x,h-x,u-x,n-h-u+x),0)
        for col in zip(*rows):
            if isinstance(col[0],F):
                self.assertLess(min(col),0)
                self.assertGreater(max(col),0)
        self.assertEqual(list(completions(strata,122)),[])
