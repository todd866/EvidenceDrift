import os
import unittest
from fractions import Fraction as F
from sealvisits import read, limits
from missedshare import evidence, threshold, tables, gain


class Audit(unittest.TestCase):
    def test_tables(self):
        rows = list(read(os.environ['SEAL_DATA']))
        self.assertEqual(list(map(sum, list(zip(*rows))[1:])), [1291,102,352,847,1199])
        self.assertEqual([i for i, (_, a, b, _, _, n) in enumerate(rows)
                          if b and a-b == n], [2])
        self.assertEqual(sum(r[2] > 0 for r in rows), 18)
        self.assertEqual(rows[2][1:], (61,6,17,38,55))

    def test_limits(self):
        for total, target, k in [(71,61,15), (55,17,15)]:
            feasible = [i for i in range(k+1) if i <= target and k-i <= total-target]
            self.assertEqual(feasible, list(range(limits(total,target,k)[0],16)))

    def test_visibility(self):
        for n in (303,331):
            for row in tables(n,2):
                self.assertEqual(gain(row, F(0)), 0)
                self.assertLessEqual(gain(row, F(1,2)), gain(row, F(1)))
                q = threshold(row, 2)
                self.assertEqual(evidence(row,q,q), 2)
                self.assertEqual(evidence(row,0,0), 1)
                self.assertLess(evidence(row,F(3,5),F(9,10)), 1)
                self.assertLess(evidence(row,F(1,2),F(1,2)), 2)
