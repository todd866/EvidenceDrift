import os
from pathlib import Path
import unittest
import numpy as np
from huboasis import match, points, errors, SITES, arc


class TestOasis(unittest.TestCase):
    def setUp(self):
        self.root = Path(os.environ["HUB_DIR"])

    def test_match(self):
        c = match(self.root)
        self.assertEqual(
            [[n for n, m in v.values()] for v in c.values()],
            [[3], [6, 2], [2], [7, 0, 2]],
        )

    def test_tie(self):
        _, d, _ = points(self.root)
        cost = arc(SITES[:2], d[:, 1:3])
        mask, drop, r, e = errors(d, cost)
        self.assertGreater(e.sum(), 0)
        self.assertLess(np.delete(e, 2).sum(), 0)
        self.assertLess(errors(d, cost, "none")[3].sum(), 0)
        d[mask, 3] -= e.sum() / (2 * sum(drop))
        self.assertAlmostEqual(errors(d, cost)[3].sum(), 0, places=15)
