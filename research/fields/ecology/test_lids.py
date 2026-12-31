import unittest
from fractions import Fraction as F
from lids import batch_range, mixture, min_trips, tail


class Lids(unittest.TestCase):
    def test_witness(self):
        for x, y in [
            ([15] * 4 + [4] * 2, [2, 1, 1, 1, 4, 4]),
            ([12, 12, 11, 11, 11, 11], [3, 2, 2, 2, 2, 2]),
        ]:
            self.assertEqual((sum(x), sum(y)), (68, 13))
            self.assertIn(sum(i > j for i, j in zip(x, y)), batch_range(68, 13))
        self.assertEqual(batch_range(68, 13), (4, 6))
        self.assertEqual(batch_range(90, 90), (0, 0))

    def test_markers(self):
        self.assertEqual(mixture(F(5, 90), F(2, 90), 14), F(14, 9))
        self.assertEqual(tail(1, 2, 1, 2), F(5, 6))

    def test_trips(self):
        self.assertEqual(min_trips([8, 1, 2, 1], 6), 5)
        self.assertEqual(min_trips([1, 0, 0, 0], 30), 1)
