import os
import unittest
import numpy as np
from scipy.integrate import solve_ivp
from recoil import load


class Recoil(unittest.TestCase):
    def setUp(self):
        self.run_case = load(os.environ["PULSE"])

    def test_isolated_eye(self):
        # A single spring with inverse effective mass alpha.
        for h in (-20, 0, 10):
            a = 1.5 + (h / 55) ** 2 / 2
            c, f, w, _, _, imp = self.run_case(
                np.array([]), np.array([]), 1, offset=h, step=0.001
            )
            np.testing.assert_allclose(
                [c, f, w, imp],
                [4 / np.sqrt(a), 4 / np.sqrt(a), abs(h / 55) * 4 / a, 8 / a],
                atol=2e-6,
            )

    def test_reflection(self):
        g = np.array([-2.0, 1.0, 0.0])
        z = np.array([5.0, -12.0, 19.0])
        np.testing.assert_allclose(
            self.run_case(g, z, 30), self.run_case(g, -z, 30, offset=-10)
        )

    def test_independent_integrator(self):
        g = np.array([-2.0, -0.3, 1.3, 1.5])
        z = np.array([-22.0, 19.0, 25.0, -18.0])
        arm = np.r_[(z + 10) / 55, 10 / 55]

        def force(x, s):
            return np.r_[np.full(4, 0.3), 1] * np.maximum(x - np.r_[g, 0] - s * arm, 0)

        def rhs(t, state):
            x, s, v, w = state
            f = force(x, s)
            return v, w, -1.5 * f.sum(), (arm @ f) / 2

        sol = solve_ivp(
            rhs,
            [0, 6],
            [-2, 0, 4, 0],
            method="DOP853",
            rtol=1e-10,
            atol=1e-12,
            t_eval=np.linspace(0, 6, 30001),
        )
        self.assertTrue(sol.success)
        x, s, v, w = sol.y
        f = force(x[:, None], s[:, None])
        self.assertEqual(f[-1].sum(), 0)
        expected = [f[:, -1].max(), f.sum(1).max(), abs(w).max(), (4 - v[-1]) / 1.5]
        result = self.run_case(g, z, 30, step=0.001)
        np.testing.assert_allclose(result[[0, 1, 2, 5]], expected, atol=5e-6)

    def test_guard(self):
        with self.assertRaises(ValueError):
            self.run_case(np.array([1.0]), np.array([500.0]), 2)
