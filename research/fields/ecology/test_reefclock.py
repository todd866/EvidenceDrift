from itertools import product
import unittest
import reefclock as r


class Reef(unittest.TestCase):
    def test_denominators(self):
        self.assertEqual(len(r.USED), 5)
        self.assertEqual(sum(r.USED), 6234)
        self.assertEqual(r.FLAKES & r.DATED, {4, 7})
        self.assertEqual(r.BIFACES & r.DATED, {4})

    def test_direction(self):
        self.assertEqual(r.envelope([100], 1, 3, 5), [(96, 106)])
        with self.assertRaises(ValueError):
            r.envelope([100], 0, -1, 5)

    def test_exact_threshold(self):
        for lag, expected in [(162, 1), (163, 0)]:
            self.assertEqual(r.minimum_span(r.envelope(r.USED, 10, 0, lag)), expected)

    def test_direct_enumeration(self):
        for ages in product(range(4, 9), repeat=3):
            for err, rec, lag in product(range(2), repeat=3):
                choices = [{a + e - c + d for e in range(-err, err+1)
                            for c in range(rec+1) for d in range(lag+1)} for a in ages]
                best = min(max(p)-min(p) for p in product(*choices))
                self.assertEqual(r.minimum_span(r.envelope(ages, err, rec, lag)), best)
