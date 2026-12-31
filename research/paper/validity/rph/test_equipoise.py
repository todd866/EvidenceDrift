import unittest
from fractions import Fraction
from equipoise import compatible_totals


class GateTest(unittest.TestCase):
    def test_minimum(self):
        for n in range(1, 45):
            for k in range(n + 1):
                for p in (Fraction(0), Fraction(1, 2), Fraction(17, 20), Fraction(99, 100)):
                    m = compatible_totals(k, n, p)
                    self.assertGreaterEqual(m, n)
                    self.assertGreaterEqual(m-k, m*p)
                    if m > n:
                        self.assertLess(m-1-k, (m-1)*p)

    def test_invalid(self):
        for k, n, p in [(43, 42, 0), (-1, 0, 0), (1, 1, 1)]:
            with self.assertRaises(ValueError):
                compatible_totals(k, n, p)
