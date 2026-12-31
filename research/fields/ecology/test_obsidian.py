"""Check the maximum permitted common sampling rate via linear programming."""

import unittest
from scipy.optimize import linprog
import numpy as np
from obsidian import measure


class Selection(unittest.TestCase):
    def test_capacity(self):
        blue, green, total, width = measure("_lrg")
        self.assertEqual(width, 1114)
        for layers, peak in [([7, 8, 10], 1394), (list(blue), 2279)]:
            constraints = []
            for i in layers:
                for k, v in enumerate([blue[i], green[i], width - blue[i] - green[i]]):
                    row = [0.0, 0.0, 0.0, v / width]
                    row[k] = -1.0
                    constraints.append(row)
            result = linprog(
                [0, 0, 0, -1],
                A_ub=constraints,
                b_ub=np.zeros(len(constraints)),
                A_eq=[[1, 1, 1, 0]],
                b_eq=[1],
            )
            self.assertTrue(result.success)
            self.assertAlmostEqual(-result.fun, width / peak)
