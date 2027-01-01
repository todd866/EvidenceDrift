import os
from pathlib import Path
import unittest
import numpy as np
from scipy.optimize import milp, LinearConstraint
from neandreturn import read, span, recovery


def reconstruct(p, a, t, ai, ti):
    # A null cell, then all combinations of date, fraction and BF bin.
    bins = np.array(
        [(0, 0, 0)]
        + [(x, y, z) for x in range(1, 9) for y in range(1, 6) for z in range(1, 11)]
    )
    x, y, z = bins.T
    eq = [
        np.ones(len(x)),
        *[x == i for i in range(9)],
        *[y == i for i in range(6)],
        *[z >= i for i in range(1, 11)],
    ]
    q = np.r_[100, a, t, p]
    low = np.maximum(np.ceil(q * 3 - 1.5), 0)
    high = np.minimum(np.floor(q * 3 + 1.5), 300)
    low[0] = 300
    out = []
    for threshold in [1, 9]:
        obj = ((x == ai) & (y == ti) & (z >= threshold)).astype(float)
        for sign in [1, -1]:
            ans = milp(
                sign * obj,
                integrality=1,
                constraints=LinearConstraint(np.array(eq), low, high),
                options={"mip_rel_gap": 0},
            )
            assert ans.success
            out.append(round(sign * ans.fun))
    return out


class Check(unittest.TestCase):
    def test_rounding(self):
        for p in range(101):
            valid = [i for i in range(301) if abs(i / 3 - p) <= 0.5]
            self.assertEqual(span(p), (min(valid), max(valid)))

    def test_tables(self):
        p, a, t, s = read(Path(os.environ["HUB_DIR"]))
        for i in range(10):
            args = p[:, i], a[:, i], t[:, i], i % 2 + 1, i // 2 + 1
            self.assertEqual(recovery(*args), reconstruct(*args))
        self.assertEqual(max(s[0].values()), 123)
        self.assertEqual(max(s[1].values()), 67)
