import unittest

import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import expm

import lineages as l


class Check(unittest.TestCase):
    def test_wait(self):
        g = l.generator(0.004, 0.001, 3414, 2000)
        y, _ = quad_vec(lambda t: expm(g * t).sum(1), 0, 400)
        y += expm(g * 400).sum(1) * 20000
        np.testing.assert_allclose(
            l.means(g), np.array([[y[0], y[1]], [y[1], y[2]]]), rtol=1e-10
        )
        z = l.means(l.generator(0, 0, 10000, 10000))
        np.testing.assert_allclose(z, [[20000, 20400], [20400, 20000]])

    def test_reflection(self):
        for p, q in [(0.002, 0.001), (0.004, 0.001), (0.008, 0.002), (0.001, 0.00025)]:
            for t in (200, 400, 800):
                for base in (10000, 20000, 40000):
                    n = l.tune(p, q, t=t, base=base)
                    a = l.means(l.generator(p, q, n, 2000), t, base)
                    b = l.means(l.generator(q, p, 2000, n), t, base)
                    np.testing.assert_allclose(a, b, rtol=0, atol=1e-6)

    def test_control(self):
        for p, q in [(0.004, 0.001), (0.001, 0.004), (0.002, 0.002)]:
            g = l.generator(p, q, 3000, 5000)
            old = l.means(g, 200)
            for t in (50, 100):
                paths = [l.serial(p, q, g, j, t=200 + j) for j in (t, 2 * t)]
                z = [l.ratio(v, j, old[1, 1]) for v, j in zip(paths, (t, 2 * t))]
                self.assertAlmostEqual(l.share(*z), p / (p + q))
                np.testing.assert_allclose(
                    l.recover(old, paths[0], t), l.ancestry(p, q, t)[:, 0]
                )

    def test_pulse(self):
        # Independent analytic expression for a constant share with changing speed.
        a = 0.8 * np.expm1(0.5)
        b = 0.8 * np.expm1(1.5)
        self.assertTrue(0.15 < l.share(a, b) < 0.16)
        with self.assertRaises(ValueError):
            l.share(0.5, 0.8)


class Bridge(unittest.TestCase):
    def test_directions(self):
        for mid in [np.array([500.0, 900.0]), np.array([700.0, 500.0])]:
            for p, q in [(0.008, 0.002), (0.002, 0.003), (0.001, 0.004)]:
                v = l.ancestry(p, q, 100)
                got = l.bridge(mid, 100 + v @ mid, 100)
                np.testing.assert_allclose(got, [v[1, 0], v[0, 1], p / (p + q)])

    def test_degenerate(self):
        with self.assertRaises(ValueError):
            l.bridge([30, 30], [130, 130], 100)
