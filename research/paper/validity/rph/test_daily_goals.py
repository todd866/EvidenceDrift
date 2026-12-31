from itertools import product
import unittest

from daily_goals import compare


class PairedTest(unittest.TestCase):
    def test_competing_paths(self):
        start = (False, True)
        for end, effect in [((True, True), 0), ((False, False), -1)]:
            out = compare([(start, end, True)])
            self.assertEqual(out["forecast_gain"], 1)
            self.assertEqual(out["correct_gain"], (effect, effect))

    def test_sharp_bounds(self):
        cases = list(product((False, True), repeat=2))
        for a, b, c, d in product(cases, repeat=4):
            out = compare([(a, b, None), (c, d, None)])
            gains = [int(b[1] == x) - int(a[1] == x) +
                     int(d[1] == y) - int(c[1] == y)
                     for x, y in cases]
            self.assertEqual(out["correct_gain"], (min(gains), max(gains)))
            self.assertEqual(out["adjudicate"], (a[1] != b[1]) + (c[1] != d[1]))

    def test_invalid(self):
        for rows in [[], [((False, None), (True, True), True)],
                     [((False, False), (True, True), 2)]]:
            with self.assertRaises(ValueError):
                compare(rows)
