import unittest
from math import exp

from evaluation.diabetes_genotype import GENOTYPES, effects, report
from evaluation.inverse_variance import pool
from evaluation.wound_forest import contrasts, hedges
from evaluation.wound_forest import report as wound_report


class ReviewReplay(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(
            [(sum(a), sum(b)) for a, b in GENOTYPES],
            [(204, 209), (738, 610), (995, 967), (148, 147)],
        )
        self.assertEqual(
            [round(exp(x), 2) for x, _ in effects()], [0.38, 1, 0.97, 0.15]
        )
        r = report()
        self.assertAlmostEqual(r["asian"]["p"], 0.3398425, 6)
        self.assertAlmostEqual(r["italy"]["p"], 0.0151684, 6)
        self.assertAlmostEqual(r["all"]["heterogeneity_p"], 0.0153136, 6)
        self.assertAlmostEqual(r["all"]["p"], 0.1391321, 6)
        self.assertAlmostEqual(r["asian"]["heterogeneity_p"], 0.0672337, 6)
        self.assertLess(r["asian"]["lo"], 1)
        self.assertGreater(r["asian"]["hi"], 1)
        with self.assertRaises(ValueError):
            pool([(1, 0), (2, 1)])

    def test_plots(self):
        r = wound_report()
        self.assertEqual(len(contrasts()), 25)
        for k, n, est, q in [
            ("2A_plotted", 8, 1.06, 9.76),
            ("2A_all", 11, 2.69, 88.87),
            ("2B_plotted", 6, 1.85, 14.30),
            ("2_plotted", 14, 1.41, 28.53),
            ("3A_plotted", 4, 5.80, 28.94),
            ("3B_plotted", 4, 4.34, 30.88),
            ("3_plotted", 8, 4.90, 60.03),
        ]:
            self.assertEqual(
                (r[k]["k"], round(r[k]["estimate"], 2), round(r[k]["Q"], 2)),
                (n, est, q),
            )
        self.assertAlmostEqual(r["3A_plotted_without_33"]["p"], 0.08814, 5)
        self.assertLess(r["3A_plotted_without_33"]["lo"], 0)
        self.assertGreater(r["2A_plotted_without_33"]["lo"], 0)
        self.assertGreater(r["3B_plotted_without_33"]["lo"], 0)
        with self.assertRaises(ValueError):
            hedges(1, 0, 3, 2, 0, 3)

    def test_independent_fits(self):
        try:
            import numpy as np
            from statsmodels.stats.meta_analysis import combine_effects
        except ImportError:
            self.skipTest("optional statsmodels")
        c = contrasts()
        for vals in (
            list(effects())[:3],
            list(effects()),
            [v for (g, i), v in c.items() if g == "3A"],
            [v for (g, i), v in c.items() if g == "3A" and i != 33],
            [v for (g, i), v in c.items() if g == "2A"],
        ):
            fit = combine_effects(*np.array(vals).T, method_re="chi2")
            r = pool(vals)
            self.assertAlmostEqual(r["estimate"], fit.mean_effect_re, 10)
            self.assertAlmostEqual(r["lo"], fit.conf_int()[1][0], 10)
