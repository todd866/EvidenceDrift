import unittest
from pathlib import Path
import numpy as np
from backing import first_run, solve, threshold


class Backing(unittest.TestCase):
    def test_runs(self):
        rows = np.array([[0,1,1,0,1], [1,0,0,0,1], [0,0,1,1,1], [1]*5], bool)
        np.testing.assert_array_equal(first_run(rows), [2,1,3,5])

    def test_crossing(self):
        g = np.array([-1., 5., -2.])
        m = np.array([1., 0., .1])
        mask = np.array([True, False, False])
        base, t = solve(g, np.full(3, 2.))
        k = threshold(g, m, mask, t)
        self.assertTrue(0 < k < 1)
        for offset in (-.01, 0., .01):
            c, _ = solve(g-m, np.where(mask, 2*(k+offset), 2.))
            if offset:
                self.assertLess((c-base)*offset, 0)
            else:
                self.assertAlmostEqual(c, base)

    def test_unmodified_replay(self):
        root = Path(__file__).parent
        ref = {}
        for line in (root/'transfer.txt').read_text().splitlines():
            a = line.split()
            if a[0].startswith('CT') and a[2:5] == ['0','vertical','4']:
                ref[a[0][2:], a[1]] = (a[5], float(a[6]))
        self.assertEqual(len(ref), 6)
        rows = (root/'backing.txt').read_text().splitlines()[1:]
        self.assertEqual(len(set(tuple(r.split()[:4]) for r in rows)), 90)
        for line in rows:
            cut, ht, mask, k, n, better, worse, new, gain, shared, req = line.split()
            self.assertEqual(n, ref[cut, ht][0])
            self.assertGreaterEqual(float(shared), 0)
            if float(k) == 1:
                self.assertAlmostEqual(float(gain), ref[cut, ht][1], delta=.00006)
            if float(k) > float(req):
                self.assertEqual(int(worse)-int(new), 0)
