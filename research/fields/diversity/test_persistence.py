import unittest
from contextlib import redirect_stdout
from io import StringIO
import numpy as np
from persistence import stages, capacity, simulate
from refuges import exchange


class Checks(unittest.TestCase):
    def setUp(self):
        self.f = np.zeros(81)
        self.f[15:50] = 2.345 / 35
        self.q = np.ones((3, 121))

    def test_clock(self):
        s, p, g, r0, gen = stages(self.f)
        surv = np.r_[1, np.cumprod(s)]
        self.assertAlmostEqual(sum(surv * self.f / g ** np.arange(1, 82)), 1)
        self.assertAlmostEqual(r0, g**gen)
        np.testing.assert_allclose(surv / g ** np.arange(81) * p[0], p)

    def test_flat(self):
        lo, hi, k = capacity(self.q)
        for v in (lo, hi):
            np.testing.assert_equal(v, np.ones_like(v))
        np.testing.assert_equal(k, np.full_like(k, 47000))

    def test_exchange(self):
        a, b = np.array([40.0, 7.0]), np.array([60.0, 0.0])
        exchange(a, b, 0.01)
        np.testing.assert_allclose(a + b, [100, 7])
        np.testing.assert_allclose(a, [40.2, 6.93])

    def test_explicit_matrix(self):
        n = 8
        rng = np.random.default_rng(61913)
        s, p, _, _, gen = stages(self.f)
        rng.uniform(50000, 60000, n)
        rng.uniform(1.0, 1.0, n)
        x = np.tile(650 * p, (n, 1))
        mats = np.zeros((n, 81, 81))
        ages = np.arange(80)
        low = x.sum(1)
        alpha = ((1 - s) / 0.0025 - 1 / s) * s**2
        beta = alpha * (1 / s - 1)
        # Match floating point expression order in the generator so that
        # rejection sampling draws the same sequence on all ages.
        scale = s * (1 - s) / 0.0025 - 1
        np.testing.assert_allclose([alpha, beta], [s * scale, (1 - s) * scale])
        for _ in range(round(100 * gen)):
            shock = rng.random(n) < 0.14 / gen
            mats[:, 0] = rng.normal(1.0, 0.05, n)[:, None] * self.f
            draw = rng.beta(
                (s * scale)[:, None], ((1 - s) * scale)[:, None], size=(80, n)
            )
            mats[:, ages + 1, ages] = (
                draw.T
                * np.where(shock, 0.5, 1)[:, None]
                * np.where(x.sum(1) > 47000, 0.98, 1)[:, None]
            )
            x = (mats @ x[:, :, None])[:, :, 0]
            low = np.minimum(low, x.sum(1))
        out = StringIO()
        with redirect_stdout(out):
            simulate(self.f, self.q, n)
        rows = out.getvalue().split("base below female thresholds\n")[-1].splitlines()
        self.assertEqual(len(rows), 8)
        for line in rows:
            threshold, observed = map(int, line.split())
            self.assertEqual(sum(low < threshold), observed)
