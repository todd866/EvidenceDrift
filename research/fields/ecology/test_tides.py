import itertools
import unittest
import tides as t


class Maps(unittest.TestCase):
    def test_moments(self):
        for m in (141, 300, 480):
            law = t.map_law(m)
            self.assertEqual(
                [sum(p * x**i for x, p in law) for i in range(3)], [1, 141, 68722]
            )
            with self.assertRaises(ValueError):
                t.map_law(500)

    def test_direct(self):
        for m in (141, 300, 480):
            law = t.map_law(m)
            for k in (1, 2, 4):
                from math import prod

                direct = sum(
                    max(x for x, p in row) * prod(p for x, p in row)
                    for row in itertools.product(law, repeat=k)
                )
                self.assertEqual(t.best(law, k), direct)

    def test_trade(self):
        for m in (141, 300, 480):
            b = t.best(t.map_law(m), 4)
            q = t.threshold(b, 25)
            self.assertEqual(180 * (q * b + (1 - q) * 141), 25 * 1492 + 155 * 141)
            self.assertEqual(q < 1, m == 480)
