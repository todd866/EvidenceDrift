import unittest
import numpy as np
from scipy.special import ndtri
from scipy.stats import rankdata
from ustpower import local, rank, tails, extended, segment_stats, curve_stats, D


class Checks(unittest.TestCase):
    def test_ties(self):
        a = np.array([[1], [1], [2], [3], [3], [4]])
        np.testing.assert_allclose(tails(a).ravel(), [4 / 6, 4 / 6, 1, 1, 1, 2 / 6])
        self.assertEqual(rank(a)[0], 3)
        self.assertEqual(rank(np.zeros((8, 2)))[0], 8)

    def test_neighbors(self):
        a = np.random.default_rng(42).integers(0, 20, (55, 6))
        z = ndtri((rankdata(a, axis=0) - 0.5) / len(a))
        d = np.sort(np.linalg.norm(z[:, None] - z[None, :], axis=2), axis=1)[:, 10]
        self.assertEqual(local(a), int(np.sum(d >= d[0])))
        self.assertEqual(local(a), local(3 * a + 5))

    def test_moments(self):
        rng = np.random.default_rng(23)
        copies, lens = extended(rng, np.ones(2000), 10, 245)
        self.assertAlmostEqual(
            lens.sum(), sum((a[1::2] - a[::2]).sum() for a in copies)
        )
        self.assertTrue(all((np.diff(a) >= 0).all() for a in copies))
        self.assertAlmostEqual(lens.sum() / 4000, 0.0242, delta=0.0015)
        self.assertAlmostEqual(len(lens) / 4000, 0.0242 * (127.5 + 1), delta=0.14)

    def test_stats(self):
        r, g, n = segment_stats([np.r_[0.001, 0.002, np.full(120, 0.012)]])[0]
        self.assertAlmostEqual(r, 100)
        self.assertAlmostEqual(g, 0)
        self.assertEqual(n, 120)
        long, short, c = curve_stats(np.exp(-D * 123)[None, :])[0]
        self.assertEqual((long, short), (123, 123))
        self.assertLessEqual(c, 1e-10)

    def test_long_fit(self):
        import os
        from ustem import solver

        solve = solver(os.environ["EM_LIB"])
        for x in [
            np.full(110, 0.009),
            np.r_[np.full(115, 0.006), np.full(5, 0.00001)],
            np.random.default_rng(42).exponential(0.009, 125),
        ]:
            stat, a, b, p, step = solve(x)
            self.assertAlmostEqual(p / a + (1 - p) / b, x.mean())
            ll = np.log(p * a * np.exp(-a * x) + (1 - p) * b * np.exp(-b * x)).sum()
            self.assertAlmostEqual(2 * (ll - len(x) * (-np.log(x.mean()) - 1)), stat)
            self.assertTrue(0 <= step <= 1000)

    def test_published_rates(self):
        import pymupdf, os
        from ustdate import read

        path = os.environ["RANIS_TABLE"]
        read(path)
        with pymupdf.open(path) as d:
            rows = " ".join(d[109].get_text().split()).split("Ust’-Ishim ")[1:]
        values = []
        for row in rows:
            t = row.split()
            r, a, b, p = map(float, [t[3], t[5], t[7], t[9]])
            self.assertAlmostEqual(r, 1 / (p / a + (1 - p) / b), delta=0.005)
            values.append(max(a, b))
        self.assertEqual(len(values), 6)
        self.assertEqual(sum(v > 900 for v in values), 4)
