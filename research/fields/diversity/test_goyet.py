import unittest
from goyet import triangle, K, G, parse


class GoyetTest(unittest.TestCase):
    def setUp(self):
        self.header = (None,) * 4 + ("F4", "Z")
        self.r = [
            ("Mbuti.DG", "ref", p, x, y, 1, 1, 1, 123)
            for p, x, y in [(K, G, 0.003), (K, "X", 0.002), (G, "X", -0.001)]
        ]

    def test_same_weights(self):
        d = parse([self.header, *self.r])
        self.assertEqual(triangle(d, "ref"), {"X": (0, 123, 2000, -1000)})

    def test_conflict(self):
        with self.assertRaises(AssertionError):
            parse([self.header, *self.r, (*self.r[0][:-1], 124)])

    def test_duplicate(self):
        self.assertEqual(len(parse([self.header, *self.r, self.r[0]])), 3)
