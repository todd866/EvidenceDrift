import os
from unittest import TestCase
from pathlib import Path
import numpy as np
from routes import load, distances, validate


class Tests(TestCase):
    def setUp(self):
        self.x, self.y, self.loc, self.f, self.pub, self.sites = load(
            Path(os.environ["ROUTES_DATA"])
        )

    def test_tables(self):
        p = self.pub
        self.assertEqual(p.shape, (68, 4))
        self.assertTrue(np.all(p[:, 1] <= p[:, 3]))
        self.assertEqual(list(p[23]), [2, 98.691, 1, 217.527])
        chosen = p[p[:, 1] <= 11.34]
        self.assertEqual(list(np.bincount(chosen[:, 0].astype(int))), [11, 7])
        both = chosen[chosen[:, 3] <= 11.34]
        self.assertEqual(len(both), 9)
        cc = p[self.sites == "Corner Cave"]
        self.assertEqual(
            list(np.bincount(cc[cc[:, 3] <= 11.34, 0].astype(int))), [5, 3]
        )
        self.assertEqual(
            list(np.bincount(cc[cc[:, 1] <= 11.34, 0].astype(int))), [6, 7]
        )
        self.assertTrue(np.all(both[:, 0] + both[:, 2] == 1))

    def test_geometry(self):
        # With four affinely independent centers in 3D this equals full Mahalanobis distance.
        rng = np.random.default_rng(42)
        x = rng.normal(size=(40, 3))
        y = np.arange(40) // 10
        c = x.reshape(4, 10, 3).mean(axis=1)
        dev = x - c[y]
        v = dev.T @ dev / 36
        ref = [[u @ np.linalg.solve(v, u) for u in row - c] for row in x]
        np.testing.assert_allclose(distances(x, y, x), ref, atol=1e-10)

    def test_holdouts(self):
        self.assertEqual(len(set(self.loc)), 25)
        for loc in set(self.loc):
            self.assertEqual(len(set(self.y[self.loc != loc])), 4)
        d = validate(self.x, self.y, self.loc, 0)
        self.assertEqual(int(sum(d.min(1) <= 11.34)), 12)
        self.assertEqual(int(sum(d.argmin(1) == self.y)), 56)
