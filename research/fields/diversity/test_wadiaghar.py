import unittest
import numpy as np
from scipy.optimize import linprog
from wadiaghar import required, feasible, STRATA


class CheckOrder(unittest.TestCase):
    def test_linear_program(self):
        rng = np.random.default_rng(42)
        g = STRATA
        I = np.eye(len(g))
        for common in [True, False]:
            for _ in range(50):
                w = np.column_stack(
                    [rng.uniform(30, 50, len(g)), rng.uniform(0.4, 6, len(g))]
                )
                m, h = w.T
                order = [
                    np.r_[I[i] - I[j], 0.0]
                    for i, j in np.ndindex(len(g), len(g))
                    if g[i] < g[j] or (common and g[i] == g[j])
                ]
                result = linprog(
                    np.r_[np.zeros(len(g)), 1.0],
                    np.vstack([np.c_[I, -h], np.c_[-I, -h], order]),
                    np.r_[m, -m, np.zeros(len(order))],
                    bounds=[(None, None)] * len(g) + [(0, None)],
                )
                self.assertTrue(result.success)
                self.assertAlmostEqual(required(w, g, common)[0], result.fun)

    def test_delayed_deposition(self):
        data = np.array([[45500.0, 6474.0], [39737.0, 500.0]])
        self.assertFalse(feasible(data, np.arange(2), 0.5, False)[0])
        self.assertTrue(feasible(data, np.arange(2), 1.0, False)[0])
        data[1, 0] -= 1300
        self.assertFalse(feasible(data, np.arange(2), 1.0, False)[0])
