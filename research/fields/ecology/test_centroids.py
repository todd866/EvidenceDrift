import os
from unittest import TestCase
from centroids import COLUMNS, subset, distances, call, Path, np


class Regions(TestCase):
    def setUp(self):
        self.path = Path(os.environ["ROUTES_DATA"])

    def test_inputs(self):
        x, y, loc, f, p, sites = subset(self.path)
        self.assertEqual(len(set(COLUMNS)), 41)
        self.assertEqual(x.shape, (86, 41))
        self.assertEqual(f.shape, (68, 41))
        self.assertEqual(len(set(loc)), 25)
        self.assertEqual(list(np.bincount(y)), [20, 47, 11, 8])

    def test_projection(self):
        # Independent discriminant basis via solves with within-region covariance.
        for half in (True, False):
            x, y, loc, f, p, sites = subset(self.path, half)
            for code in [None, *np.unique(loc)]:
                t = loc != code
                a = x[t] / x[t].std(0)
                means = np.array([a[y[t] == j].mean(0) for j in range(4)])
                eps = a - means[y[t]]
                cov = eps.T @ eps / (len(a) - 4)
                h = np.linalg.solve(cov, (means[1:] - means[0]).T)
                delta = (f[:, None, :] / x[t].std(0) - means) @ h
                q = np.einsum(
                    "ijk,kl,ijl->ij", delta, np.linalg.inv(h.T @ cov @ h), delta
                )
                np.testing.assert_allclose(
                    q, distances(x[t], y[t], f), rtol=1e-7, atol=1e-7
                )

    def test_matches(self):
        x, y, loc, f, p, sites = subset(self.path)
        accepted = p[:, 1] <= 11.34
        new = call(distances(x, y, f)) < 2
        self.assertEqual((sum(accepted & new), sum(accepted | new)), (17, 20))
        for code in np.unique(loc):
            t = loc != code
            new &= call(distances(x[t], y[t], f)) < 2
        self.assertFalse(any(new))
