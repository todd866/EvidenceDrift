import unittest

from evaluation.check_direction import agreement, assess, timing
from evaluation.direction import compare, directional_p, peters_lower, peters_slope
from evaluation.trial_units import combine_doses, random_rr, support


class DirectionCheck(unittest.TestCase):
    def test_doses_are_not_trials(self):
        a = {
            "srid": "2",
            "maid": "7",
            "studyid": "1",
            "net_i": "drug",
            "net_c": "control",
            "t1": "6",
            "t2": "6",
            "r1": "4",
            "n1": "15",
            "r2": "1",
            "n2": "14",
            "Citation": "one",
        }
        a["Registration number"] = "NCT00000001"
        b = dict(a, studyid="2", r1="3")
        self.assertEqual(combine_doses([a, b]), [(7, 30, 1, 14)])
        self.assertEqual(support([a, b], minimum=2)["reviews_below"], ["2"])
        c = dict(a, studyid="3", maid="8")
        d = dict(c, studyid="4", Citation="two")
        self.assertEqual(support([a, b, c, d], minimum=2)["reviews_below"], [])
        self.assertEqual(support([a, b, c, d], "id", 2)["below"], 2)
        self.assertEqual(support([a, dict(b, t1="NA")], minimum=2)["below"], 0)
        self.assertEqual(
            support([a, {**b, "Registration number": ""}], minimum=2)["below"], 0
        )
        for bad in ([a, a], [a, dict(b, n2="19")], [a, c], [a, dict(b, r1="16")]):
            with self.assertRaises(ValueError):
                combine_doses(bad)
        for bad in ([a, a], [a, dict(b, srid="3")], [a]):
            with self.assertRaises(ValueError):
                support(bad, minimum=2)

    def test_binary_estimates(self):
        for n in (3, 4, 8, 9, 18):
            z = [(1 + i % 3, 15 + i, 2 + i % 2, 14 + i) for i in range(n)]
            y = [(b, m, a, q) for a, q, b, m in z]
            self.assertAlmostEqual(peters_lower(z) + peters_lower(y), 1)
            x, lo, hi = random_rr(z)
            self.assertAlmostEqual(x * random_rr(y)[0], 1)
            self.assertLess(lo, x)
            self.assertGreater(hi, x)
        with self.assertRaises(ValueError):
            peters_lower(z[:2])
        with self.assertRaises(ValueError):
            random_rr([(0, 10, 1, 20), *z])

    def test_same_result_in_two_timing_groups(self):
        a = [None] * 32
        a[4:11] = [3, 2, 40, 1, 35, 20, 20]
        a[12:14], a[21], a[30:] = [9, "source"], "Retro", ["a", "b"]
        b = a.copy()
        b[12], b[21] = 12, "Pro"
        self.assertEqual(timing([a, b]), [{"ma": 3, "studies": [9, 12]}])
        for k, other in [(21, "Retro"), (29, 1), (4, 9), (6, 39), (7, None)]:
            c = b.copy()
            c[k] = other
            self.assertEqual(timing([a, c]), [])

    def test_supplement_alignment(self):
        groups = {9: [(1, 20, 1, 20), (2, 10, 1, 10), (2, 50, 3, 50)]}
        row = ["1*", None, 0.12, None, None, None, None, 0.06]
        self.assertEqual(assess(groups, [row])["switches"], [1])
        for bad in ([], [row, row], [[2, *row[1:]]], [[*row[:7], 0.4]]):
            with self.assertRaises(ValueError):
                assess(groups, bad)
        self.assertEqual(agreement([True, False], [False, True])["kappa"], -1)
        self.assertIsNone(agreement([True], [True])["kappa"])

    def test_small_trial_reports_less_harm(self):
        data = [(0, 10, 2, 10), (4, 25, 4, 25), (20, 100, 10, 100)]
        self.assertLess(peters_slope(data), 0)
        self.assertAlmostEqual(
            peters_slope(data),
            -peters_slope([(b, m, a, n) for a, n, b, m in reversed(data)]),
        )
        for invalid in (
            [],
            [(1, 10, 2, 10)] * 2,
            [(0, 10, 0, 5)],
            [(2, 1, 0, 3)],
            [(1.5, 5, 2, 8)],
        ):
            with self.assertRaises(ValueError):
                peters_slope(invalid)

    def test_opposite_tail_changes_decision(self):
        result = compare(1.5, 0.16, 0.08, "less", alpha=0.1)
        self.assertEqual(result["tail"], "opposite")
        self.assertAlmostEqual(result["expected"], 0.92)
        self.assertTrue(result["reported_below"])
        self.assertFalse(result["expected_below"])
        self.assertFalse(result["near_cutoff"])

    def test_sign_and_alternative(self):
        for sign in (-1, 1):
            a = directional_p(sign, 0.3, "less")
            b = directional_p(sign, 0.3, "greater")
            self.assertAlmostEqual(a + b, 1)
            self.assertEqual(a, directional_p(-sign, 0.3, "greater"))
        self.assertEqual(compare(0, 1, 0.5, "less", alpha=0.05)["tail"], "ambiguous")

    def test_neither_and_boundaries(self):
        self.assertEqual(compare(-1, 0.2, 0.2, "less", alpha=0.1)["tail"], "neither")
        a = compare(-1, 0.2, 0.0999999, "less", alpha=0.1)
        self.assertTrue(a["near_cutoff"])
        self.assertFalse(a["expected_below"])
        self.assertTrue(a["reported_below"])
        for t, p in [(0, 0.2), (float("inf"), 0.5), (1, 1.1), (1, float("nan"))]:
            with self.assertRaises(ValueError):
                directional_p(t, p, "less")
        with self.assertRaises(ValueError):
            directional_p(1, 0.2, "auto")
        with self.assertRaises(ValueError):
            compare(1, 0.2, 1.2, "less", alpha=0.1)
