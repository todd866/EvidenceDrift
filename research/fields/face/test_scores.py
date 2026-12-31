import os
import unittest
from itertools import product
import numpy as np
from scipy.optimize import milp, LinearConstraint
from scores import read, bounds, band_bounds


def extrema(rows, n):
    # Independent integer program, using actual grade triples and one
    # pair-only variable for each possible omitted pair difference.
    triples = list(product(range(1, 6), repeat=3))

    def vector(a, b, c):
        return [
            int(abs(i - j) == k) for i, j in [(a, b), (a, c), (b, c)] for k in range(5)
        ] + [1]

    matrix = np.array(
        [vector(*t) for t in triples] + np.eye(16, dtype=int)[:15].tolist()
    ).T
    target = np.array(sum(map(list, rows), []) + [n])
    for statistic in [lambda t: len(set(t)) == 1, lambda t: min(t) < 4 <= max(t)]:
        cost = np.array([int(statistic(t)) for t in triples] + [0] * 15)
        result = []
        for sign in [1, -1]:
            m = milp(
                sign * cost,
                integrality=1,
                constraints=LinearConstraint(matrix, target, target),
                options={"mip_rel_gap": 0},
            )
            assert m.success and np.array_equal(matrix @ np.rint(m.x), target)
            result.append(round(sign * m.fun))
        yield tuple(result)


class TestViews(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = list(read(os.environ["PDF"], os.environ["XML"]))

    def test_bars(self):
        self.assertEqual(
            [[sum(r) for r in rows] for *_, rows in self.data], [[45, 46, 45], [50] * 3]
        )
        self.assertEqual([ks["BC"] for _, _, ks, _ in self.data], [0.694, 0.718])

    def test_integer_program(self):
        for *_, rows in self.data:
            for n, lo, hi in band_bounds(rows):
                same, cross = extrema(rows, n)
                values = [a for a, _ in dict(bounds(rows))[n]]
                self.assertEqual(same, (min(values), max(values)))
                self.assertEqual(cross, (lo, hi))

    def test_common(self):
        self.assertEqual(dict(bounds(self.data[0][-1]))[45], [(16, 1)])
