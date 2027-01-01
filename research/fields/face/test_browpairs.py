import unittest
import numpy as np
from browpairs import solve, share, pair


class Pairs(unittest.TestCase):
    def test_symmetric_strip(self):
        depth, C = solve(np.ones((15, 3, 8), dtype=bool), 0, [4, 11], 2)
        self.assertEqual(list(depth), [0, 0])
        a, b, c, f = pair(C, 0, 1)
        self.assertAlmostEqual(a, b)
        self.assertAlmostEqual(f, 0.5)

    def test_direct(self):
        for a, b, c in [(3.05242, 2.23127, -0.20597), (1.92256, 1.53262, 0.01287)]:
            for pad in [0, 0.5, 2]:
                K = np.array([[a + pad, c], [c, b + pad]])
                for t in (2, 3, 4, 5):
                    force = np.linalg.solve(K, [t, t - 1])
                    self.assertTrue((force > 0).all())
                    self.assertAlmostEqual(
                        share(a, b, c, t, pad), force[0] / force.sum()
                    )

    def test_release(self):
        # q=0 until t=4 when a=1 and c=.75.
        self.assertEqual(share(1, 1, 0.75, 3), 1)
        self.assertEqual(share(1, 1, 0.75, 4), 1)
        self.assertLess(share(1, 1, 0.75, 5), 1)

    def test_report(self):
        with open("browpairs.txt") as f:
            rows = np.array(
                [[float(y) for y in l.split()] for l in f if l.startswith("26 ")]
            )
        self.assertEqual(rows.shape, (5, 10))
        for _, gap, a, b, c, _, d, e, f, _ in rows:
            self.assertGreater(gap, 0)
            self.assertLess(share(a, b, c), 0.5)
            self.assertGreater(share(d, e, f), 0.5)
            self.assertGreater(share(a, b, c, pad=a), 0.5)
