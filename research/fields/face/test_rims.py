import unittest
from itertools import product

import numpy as np

from rims import KEYS, adjust, center, gap, pairs, read


class Tests(unittest.TestCase):
    def test_pairs(self):
        y = np.arange(35).reshape(7, 5)
        expected = [y[i] - y[j] for i, j in product(range(3), range(3, 7))]
        np.testing.assert_array_equal(pairs(y), expected)
        np.testing.assert_allclose(gap(y), np.mean(expected, axis=0))

    def test_center(self):
        y = np.array([[1.0, 2.0], [10.0, 6.0], [3.0, 12.0]])
        np.testing.assert_allclose(
            center(y, np.array(["a", "b", "a"])), [[-1, -5], [0, 0], [1, 5]]
        )

    def test_adjust(self):
        x = np.arange(10.0).reshape(5, 2)[:, :1]
        z = np.arange(7.0).reshape(7, 1)
        slope = np.array([0.5, -4])
        diff = np.arange(14.0).reshape(7, 2)
        np.testing.assert_allclose(
            adjust(x, 1 + x * slope, z, 1 + z * slope + diff), diff, atol=1e-10
        )
        np.testing.assert_allclose(
            gap(adjust(x[:, :0], 1 + x * slope, z[:, :0], diff)), gap(diff)
        )

    def test_ratio(self):
        rows = [dict.fromkeys(KEYS, 1) for _ in range(2)]
        rows[0].update(XML=60, MLS=12)
        rows[1].update(XML=40, MLS=10)
        np.testing.assert_allclose(read(rows)[:, 7], [20, 25])
