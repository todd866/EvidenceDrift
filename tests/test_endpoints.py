import unittest
from itertools import product

from evaluation.dose_partitions import bell, layout_counts, options, partitions
from evaluation.endpoint_audit import (
    definitions,
    mh_ratio,
    rr_interval,
    severity_bounds,
)
from evaluation.grade_pairs import label, screen, summary


class Endpoints(unittest.TestCase):
    def test_both_sides_required(self):
        choices = {"A": (6, 30, 1, 20), "B": (7, 30, 5, 20)}
        self.assertEqual(definitions((6, 30, 5, 20), choices)["status"], "crossed")
        self.assertEqual(definitions((6, 29, 5, 20), choices)["status"], "unresolved")
        choices["C"] = (6, 30, 5, 20)
        self.assertEqual(definitions((6, 30, 5, 20), choices)["joint"], ["C"])
        with self.assertRaises(ValueError):
            definitions((9, 8, 1, 20), choices)

    def test_reversal(self):
        pairs = [(3, 20, 1, 20), (6, 20, 4, 20), (3, 20, 4, 20)]
        for row, higher in zip(pairs, [True, True, False], strict=True):
            point, lo, hi = rr_interval(row)
            self.assertEqual(point > 1, higher)
            self.assertLess(lo, 1)
            self.assertGreater(hi, 1)
        with self.assertRaises(ValueError):
            rr_interval((0, 20, 5, 20))

    def test_nested_grid_and_common_rr(self):
        rows = [(2, 10, 1, 7), (4, 17, 5, 20), (1, 8, 2, 5)]
        result = severity_bounds(rows, (4, 8, 2, 9))
        self.assertEqual(result["pairs"], 14)
        self.assertEqual(severity_bounds(rows, (2, 2, 2, 2))["pairs"], 7)
        bounds = [
            mh_ratio(rows + [(a, 8, b, 9)]) for a, b in product(range(5), range(3))
        ]
        self.assertEqual(min(bounds), mh_ratio(rows + [(0, 8, 2, 9)]))
        self.assertEqual(max(bounds), mh_ratio(rows + [(4, 8, 0, 9)]))
        self.assertAlmostEqual(mh_ratio([(2, 10, 1, 5), (4, 10, 2, 5)]), 1)
        with self.assertRaises(ValueError):
            mh_ratio([(1, 2, 0, 3)])
        for bad in [(0, 4, 0, 4), (100, 1000, 100, 1000), (2, 4, 4, 3)]:
            with self.assertRaises(ValueError):
                severity_bounds(rows, bad, limit=1000)

    def test_layouts(self):
        for n, count in enumerate([1, 1, 2, 5, 15, 52]):
            self.assertEqual(len(set(partitions(tuple(range(n))))), count)
            self.assertEqual(bell(n), count)
        trials = [[(3, 10, 2, 13), (3, 10, 2, 13)], [(1, 13, 2, 19)], [(4, 25, 1, 14)]]
        result = layout_counts(trials)
        self.assertEqual(
            [(x["comparisons"], x["layouts"]) for x in result], [(3, 1), (4, 1)]
        )
        with self.assertRaises(ValueError):
            list(options([(2, 10, 2, 20), (1, 12, 2, 19)]))
        with self.assertRaises(ValueError):
            layout_counts(trials, limit=1)

    def test_severity_screen(self):
        def row(idx, name, n):
            r = [0] * 35
            r[1] = name
            r[5:9] = [n, 10, 1, 8]
            r[12] = idx
            r[16] = "NCT12345678"
            return r

        self.assertEqual(label("All-grade\u00a0rash"), ("explicit", "rash"))
        x = row(1, "Any-grade rash", 3)
        y = row(2, "Grade 3-5 Rash", 4)
        self.assertEqual(summary(screen([x, y]))["explicit"]["candidates"], 1)
        self.assertFalse(screen([x, y, y]))
        x[1] = "rash"
        self.assertEqual(summary(screen([x, y]))["plain"]["candidates"], 1)
        x[29] = 2
        self.assertFalse(screen([x, y]))
        x[29] = 0
        y[10] = x[10] = None
        self.assertFalse(screen([x, y]))
