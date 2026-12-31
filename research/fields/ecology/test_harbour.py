from unittest import TestCase
from fractions import Fraction
from harbour import possible


class Harbour(TestCase):
    def test_exact_grid(self):
        for size, p, q in [
            (20, 250, 250),
            (30, 333, 167),
            (32, 62, 438),
            (32, 125, 375),
        ]:
            brute = set()
            for n in range(1, size):
                m = size - n
                for a in range(n + 1):
                    for b in range(m + 1):
                        mean = Fraction(a, n)
                        delta = Fraction(b, m) - mean
                        if abs(1000 * mean - p) <= Fraction(1, 2) and abs(
                            1000 * delta - q
                        ) <= Fraction(1, 2):
                            brute.add((n, a, b))
            self.assertTrue(brute)
            self.assertEqual(set(possible(size, p, q)), brute)

    def test_tie(self):
        self.assertIn((16, 1, 1), set(possible(18, 62, 438)))
