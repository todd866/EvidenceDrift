import unittest
from fractions import Fraction as Q
from cobbles import crossover, matched, rate


class Checks(unittest.TestCase):
    def test_exact(self):
        x, y = Q(7, 20) - Q(85, 657), Q(15, 46) - Q(17, 43)
        w = crossover(x, y)
        self.assertEqual(w, Q(900090, 3767201))
        for i in range(101):
            self.assertEqual(i / 100 > w, i * x + (100 - i) * y > 0)
        self.assertIsNone(crossover(x, x))

    def test_mixed(self):
        def row(z, t):
            return [None] * 3 + [t] + [None] * 4 + [z]

        a = [row(1.1, "Cobble"), row(1.3, None), row(3.2, None), row(4.0, "Outcrop")]
        b = [row(1.9, None), row(3.5, "Outcrop"), row(3.8, "Outcrop")]
        self.assertEqual(matched([a, b]), (2, [Q(1, 4), Q(1, 2)]))
        self.assertEqual(rate(a), Q(1, 2))
