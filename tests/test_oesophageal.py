import unittest
from fractions import Fraction

from evaluation.oesophageal import ROWS, classify, limits, refit, report


class EsophagealReview(unittest.TestCase):
    def test_published_and_omitted(self):
        result = report()
        f = result["full"]
        self.assertAlmostEqual(f["Q"], 37.25, places=2)
        self.assertAlmostEqual(f["p"], 0.040147, places=6)
        self.assertAlmostEqual(f["weights"][29] + f["weights"][26], 0.475, delta=0.001)
        self.assertEqual(f["rounding"], "below")
        cases = result["omit"]
        self.assertEqual(len(cases), 12)
        self.assertEqual(
            {k for k, v in cases.items() if v["rounding"] == "crosses"},
            {34, 29, 30, 21, 26, 33},
        )
        for v in cases.values():
            self.assertLess(v["ratio"], 1)
            self.assertEqual(v["rounding"], "below" if v["hi"] < 1 else "crosses")
        self.assertEqual(result["omit_26_and_29"]["rounding"], "crosses")

    def test_rounding_not_forced(self):
        self.assertEqual(limits("0.10"), (Fraction(95, 1000), Fraction(105, 1000)))
        self.assertEqual(
            classify([(1, "-0.14", "0.10"), (2, "-0.14", "0.10")]), "unresolved"
        )
        with self.assertRaises(ValueError):
            refit([ROWS[0], ROWS[0]])
        with self.assertRaises(ValueError):
            classify([(1, "-0.1", "0.00"), ROWS[0]])

    def test_statsmodels(self):
        try:
            import numpy as np
            from statsmodels.stats.meta_analysis import combine_effects
        except ImportError:
            self.skipTest("optional statsmodels check")
        for key in [None] + [k for k, _, _ in ROWS]:
            rows = [r for r in ROWS if r[0] != key]
            y = np.array([float(x) for _, x, _ in rows])
            v = np.array([float(x) ** 2 for _, _, x in rows])
            fit = combine_effects(y, v, method_re="chi2")
            r = refit(rows)
            self.assertAlmostEqual(r["ratio"], np.exp(fit.mean_effect_re), places=10)
            self.assertAlmostEqual(r["tau2"], fit.tau2, places=10)
            self.assertEqual(np.exp(fit.conf_int()[1][1]) > 1, r["hi"] > 1)
