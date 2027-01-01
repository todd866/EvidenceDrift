import unittest
from itertools import product
import whaleshares as w


class Shares(unittest.TestCase):
    def test_roundtrip(self):
        for i in range(62):
            self.assertEqual(w.count(f"{100 * i / 61:.1f}"), i)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            w.count("93.5")

    def test_inequality(self):
        # Exhaustive one-household indicator inequality without use flags.
        for b, l, r, s, a in product((0, 1), repeat=5):
            outside = b * l * r * s * (1 - a)
            self.assertGreaterEqual(outside, b + l - max(b, l) - (1 - r) - (1 - s) - a)

    def test_report(self):
        with open("whaleshares.txt") as f:
            bounds = [tuple(map(int, l.split()[:2])) for l in list(f)[7:]]
        self.assertEqual(bounds[2], (45 + 40 - 48, 40))
        self.assertEqual(bounds[5], (45 + 40 - 48 - (56 - 55) - 25, 59 - 25))
        self.assertEqual(bounds[6], (11 + 42 - 51, 34))
        self.assertEqual(bounds[7], (37 + 42 - 51, 40))
        self.assertEqual(bounds[8], (37 + 34 - 59, 34))
