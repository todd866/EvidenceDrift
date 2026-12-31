"""Cross-check by minimizing L1 distance between the two spatial mixtures."""

import unittest
import numpy as np
from scipy.optimize import linprog
from blombos import DATA, SHELL


class Spatial(unittest.TestCase):
    def test_linear_program(self):
        n = len(DATA)
        x, y = np.array([v[1:] for v in DATA]).T
        a, b = SHELL
        eye = np.eye(n)
        d = np.block([[eye, -eye, -eye], [-eye, eye, -eye]])
        ones, zeros = np.ones(n), np.zeros(n)
        for h, want in [(0, 7834 / 32327), (1, 4964 / 21601)]:
            gap = np.r_[(2 * b - h) * (2 * x - h), -(2 * a + h) * (2 * y + h), zeros]
            solution = linprog(
                np.r_[zeros, zeros, ones / 2],
                A_ub=np.vstack((d, gap)),
                b_ub=np.zeros(2 * n + 1),
                A_eq=[np.r_[ones, zeros, zeros], np.r_[zeros, ones, zeros]],
                b_eq=[1, 1],
            )
            self.assertTrue(solution.success)
            self.assertAlmostEqual(solution.fun, want, places=8)
