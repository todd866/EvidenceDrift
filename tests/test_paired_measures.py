import unittest
from importlib.util import find_spec
from itertools import product

from evaluation.direction import peters_lower
from evaluation.endpoint_audit import mh_ratio
from evaluation.paired_measures import (
    compare_measures,
    exclusive_bounds,
    grouped_grades,
    percent_signature,
    printed,
)
from evaluation.unverified_arm import scan


class PairedMeasures(unittest.TestCase):
    def test_numerical_coincidence_cannot_identify_unit(self):
        self.assertEqual(
            percent_signature((8, 100, 0, 150), (8, 0)), ("ambiguous", "ambiguous")
        )
        self.assertEqual(
            percent_signature((12, 150, 8, 150), (8, 8)), ("count", "percent_only")
        )
        self.assertEqual(
            percent_signature((5, 150, 8, 150), (8, 8)), ("neither", "percent_only")
        )
        for bad in [(5,), (True, 2), ("<1", 0)]:
            with self.assertRaises(ValueError):
                percent_signature((0, 100, 2, 50), bad)

    def test_rounding_including_both_half_ties(self):
        for n, scale in product((3, 20, 100, 200, 317), (1, 10)):
            for p in range(100 * scale + 1):
                expected = [
                    x for x in range(n + 1) if 2 * abs(100 * scale * x - p * n) <= n
                ]
                self.assertEqual(list(printed(n, p, scale)), expected)
        self.assertEqual(list(printed(200, "<1")), [1])
        self.assertEqual(list(printed(201, "<1")), [1, 2])
        for bad in [(0, 1), (2, True), (5, -1), (6, 101), (5, 1, 0), (8, "<1", 10)]:
            with self.assertRaises(ValueError):
                printed(*bad)

    def test_disjoint_grades_and_structural_zero(self):
        self.assertEqual(grouped_grades(200, 2, ("<1", "<1", "<1", 0)), [(3, 1)])
        self.assertEqual(grouped_grades(100, 10, (1, 2, 3, 4)), [(10, 7)])
        for grades in [(1, 2, 3), (1, 2, 3, 5), ("<1", 2, 3, 4)]:
            with self.assertRaises(ValueError):
                grouped_grades(100, 10, grades)
        with self.assertRaises(ValueError):
            grouped_grades(200, 10, (1, 2, 3, 4), limit=2)

    def test_every_feasible_overlap(self):
        for n in range(1, 8):
            counts = range(n + 1)
            possible = {}
            for left, right, both in product(counts, repeat=3):
                if left + right + both <= n:
                    possible.setdefault((left + both, right + both), set()).add(left)
            for a, b in product(counts, repeat=2):
                lo, hi = exclusive_bounds(n, a, b)
                self.assertEqual(set(range(lo, hi + 1)), possible[a, b])

    def test_common_population(self):
        events = [(4, 10, 1, 8), (5, 10, 2, 8)]
        result = compare_measures(events, [(8, 10, 4, 8)])
        self.assertEqual(result["active_lab_only"], [3, 6])
        self.assertEqual(result["control_lab_only"], [2, 4])
        self.assertEqual(result["events"]["ratio"], [2.0, 3.2])
        self.assertAlmostEqual(result["lab"]["difference"][0], 0.3)
        for bad in [[], [(3, 9, 2, 8)], [(1, 10, 0, 8)], [(11, 10, 1, 8)]]:
            with self.assertRaises(ValueError):
                compare_measures(events, bad)


@unittest.skipUnless(
    find_spec("numpy") and find_spec("scipy"), "requires numpy and scipy"
)
class MissingArm(unittest.TestCase):
    rows = ((2, 10, 1, 7), (4, 17, 5, 20), (1, 8, 2, 5))

    def test_batched_profile_against_every_scalar_pair(self):
        for cap, control in [(5, 4), (3, 2)]:
            ps, ratios = {}, []
            for a, b in product(range(cap + 1), range(control + 1)):
                data = [*self.rows, (a, 5, b, 4)]
                ratios.append(mh_ratio(data))
                if a + b not in (0, 9):
                    ps[a, b] = peters_lower(data)
            for batch in (1, 7):
                result = scan(self.rows, (cap, 5, control, 4), alpha=0.25, batch=batch)
                self.assertEqual(result["pairs"], len(ps))
                self.assertEqual(result["flags"], sum(p < 0.25 for p in ps.values()))
                for name, extreme in [("min", min), ("max", max)]:
                    self.assertEqual(result[name + "_pair"], extreme(ps, key=ps.get))
                    self.assertAlmostEqual(result[name + "_p"], extreme(ps.values()))
                    self.assertAlmostEqual(result[name + "_rr"], extreme(ratios))

    def test_invalid_profile(self):
        for caps in [(0, 5, 0, 4), (6, 5, 1, 4), (1000, 1000, 1000, 1000)]:
            with self.assertRaises(ValueError):
                scan(self.rows, caps)
        for rows in [self.rows[:1], [*self.rows, (0, 5, 0, 7)]]:
            with self.assertRaises(ValueError):
                scan(rows, (3, 5, 2, 4))
