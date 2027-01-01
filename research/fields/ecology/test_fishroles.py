import unittest
from itertools import combinations_with_replacement
import numpy as np
from fishroles import designs, recover, targets, bound, percent


class Fish(unittest.TestCase):
    def test_denominator(self):
        self.assertEqual(recover(np.array([91.,76.1,74.6,82.1,35.8]),68)[0],67)

    def test_union(self):
        for flag in [False, True]:
            m = designs(flag)
            np.testing.assert_array_equal(m[1:6],np.maximum(m[6:11],m[11:]))
            if flag:
                np.testing.assert_array_equal(m[1],np.maximum(m[3],m[4]))

    def test_small_census(self):
        for flag in [False, True]:
            m = designs(flag)
            # One failed salmon attempt with receipt, one successful household,
            # one with no activity. Enumerate every matching three-household table.
            row = np.array([3]+[2,2,1,1,0]*2+[0]*5)
            allowed = np.flatnonzero(m[11]==0)
            matches = [list(t) for t in combinations_with_replacement(allowed,3)
                       if np.array_equal(m[:,list(t)].sum(axis=1), row)]
            self.assertTrue(matches)
            for c in targets(m).values():
                vals = [sum(c[t]) for t in matches]
                np.testing.assert_array_equal(bound(m,row,c),[min(vals),max(vals)])
                lo,hi = percent(m,100*row[1:]/3,c)
                self.assertLessEqual(lo,100*min(vals)/3+1e-7)
                self.assertGreaterEqual(hi,100*max(vals)/3-1e-7)
