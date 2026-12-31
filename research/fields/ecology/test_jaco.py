import unittest
import numpy as np
from jaco import reach, sill, threshold


class Water(unittest.TestCase):
    def test_sill(self):
        z = np.array([[81, 80, 90], [20, 10, 24], [80, 70, 100]])
        self.assertEqual(sill(z), 24)
        z[1, 0] = 45
        with self.assertRaises(AssertionError):
            sill(z)

    def test_reach(self):
        z = np.array([0, 60, 120, 180])
        self.assertAlmostEqual(reach(z, 40), 100/60*111.2/240)
        with self.assertRaises(AssertionError):
            reach(z, -5)

    def test_direction(self):
        data = {0: {"SeaLev_shortPC1": "8.49"}, 42: {"SeaLev_shortPC1": "-75.76"}}
        self.assertEqual(threshold(data, 42), 58.54)
        self.assertEqual(threshold(data, 42, zero=True), 67.03)
        self.assertEqual(threshold(data, 42, 0), 75.76)

    def test_crossings(self):
        for d in range(0, 13001):
            self.assertEqual(d+1722 > 7576 and d+1558 <= 9310, 5854 < d <= 7752)

    def test_stack_alternative(self):
        # If using a fixed 40 m fall the critical uplift for the 24 m sill
        # lies between the cumulative values at 38 ka and 42 ka.
        self.assertLess(38*41, 1600)
        self.assertGreater(42*41, 1600)
