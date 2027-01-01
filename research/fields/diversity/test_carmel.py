import unittest

import numpy as np

from carmel import N, grouped, rare, split_blocks


class Audit(unittest.TestCase):
    def test_partition(self):
        sizes = list(split_blocks())
        self.assertEqual(len(sizes), 39)
        np.testing.assert_equal(
            [sum(sizes[:13]), sum(sizes[13:22]), sum(sizes[22:])], N.sum(1)
        )

    def test_independent(self):
        self.assertAlmostEqual(grouped([1] * 10, 0.13, 0.2), rare(10, 0.13))

    def test_single(self):
        self.assertAlmostEqual(grouped([1579], 0.02, 0.02), rare(1579, 0.02, 0.02))

    def test_two(self):
        p = 0.02
        rho = 0.1
        self.assertAlmostEqual(grouped([2], p, rho), 1 - p**2 - p * (1 - p) * rho)
