import unittest
from itertools import product
from carnivoregap import coverage, gap


class TestBounds(unittest.TestCase):
    def test_union(self):
        self.assertEqual(gap([(10, 12), (1, 8), (2, 3), (12, 14)]), 2)
        self.assertEqual(gap([(1, 5)]), 0)

    def test_silence(self):
        self.assertEqual(coverage([(0, 1), (6, 8)], 2, 5), (False, False, True, True))
        self.assertEqual(coverage([(1, 2), (6, 8)], 2, 5), (False, True, False, True))

    def test_all_dates(self):
        intervals = [(a, b) for a in range(5) for b in range(a, 5)]
        for spans in product(intervals, repeat=3):
            dates = list(product(*(range(a, b+1) for a, b in spans)))
            hits = [any(1 <= d <= 3 for d in ds) for ds in dates]
            crosses = [min(ds) <= 3 and max(ds) >= 1 for ds in dates]
            f, p, silent, through = coverage(spans, 1, 3)
            self.assertEqual((f, p, silent, through),
                             (all(hits), any(hits), all(crosses) and not any(hits), all(crosses)))
