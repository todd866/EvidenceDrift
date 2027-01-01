import unittest
from hubadjust import recover, ratio, slope
import numpy as np


class Checks(unittest.TestCase):
    def test_search(self):
        for m in [9, 20]:
            for a, b in [(1, 4), (5, 7)]:
                for x, y in [(a, m), (m, b), (m, m), (7, 8)]:
                    avg = (a / x + b / y) / 2
                    brute = [
                        (i, j)
                        for i in range(a, m + 1)
                        for j in range(b, m + 1)
                        if abs((a / i + b / j) / 2 - avg) < 2e-15
                    ]
                    self.assertEqual(recover(a, b, m, avg), brute)

    def test_ambiguity(self):
        self.assertEqual(ratio(2 / 5, 12), [(2, 5), (4, 10)])
        self.assertEqual(ratio(3 / 14, 8), [])
        self.assertEqual(ratio(3 / 14, 8, 2), [(3, 7)])

    def test_change(self):
        x = np.arange(6.0)
        y = np.sin(x)
        np.testing.assert_allclose(
            slope(x, np.column_stack([y, 2 * y])) / 1e4,
            np.polyfit(x, np.column_stack([y, 2 * y]), 1)[0],
        )
