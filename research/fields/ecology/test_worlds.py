import unittest
from itertools import combinations
import numpy as np
from worlds import BITS, NONE, ALL, constraints, extreme, tally, certificate, CHECKS


class Worlds(unittest.TestCase):
    def test_cells(self):
        np.testing.assert_array_equal(tally(BITS), np.ones(128))
        self.assertEqual(np.flatnonzero(NONE).tolist(), [120])
        self.assertEqual(np.flatnonzero(ALL).tolist(), [127])

    def test_witness(self):
        y = np.arange(128) % 3
        for sign in [-1, 1]:
            w = extreme(y, constraints(2), NONE, sign)
            for i, j in combinations(range(7), 2):
                cells = 2 * BITS[:, i] + BITS[:, j]
                np.testing.assert_array_equal(
                    np.bincount(cells, y), np.bincount(cells, w)
                )
            self.assertEqual(sum(w[-8:]), sum(y[-8:]))

    def test_triples_can_fail(self):
        # C,A,E,H vary by parity. S=P=1, L=0. Both tables have two CASP rows.
        fixed = BITS[:, 2] * BITS[:, 3] * (1 - BITS[:, 6])
        odd = BITS[:, [0, 1, 4, 5]].sum(axis=1) % 2
        y, z = fixed * (1 - odd), fixed * odd
        np.testing.assert_array_equal(constraints(3) @ (y - z), np.zeros(65))
        self.assertEqual((NONE @ y, NONE @ z), (1, 0))

    def test_bounds(self):
        for args in CHECKS:
            certificate(np.ones(128, dtype=int), *args)
