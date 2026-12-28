import unittest

from evaluation.fatigue_counts import combine, sample
from evaluation.percentage_plot import PLOT, TABLE, check, replay
from evaluation.three_years import PANEL_A, PANEL_B, fit, sensitivity


class ReviewReplay(unittest.TestCase):
    def test_figure_and_alternative_extractions(self):
        out = check()
        self.assertEqual(out["percentage_as_count"]["matches"], [9] * 4)
        self.assertEqual(out["percentage_as_percentage"]["matches"], [2, 2, 2, 1])
        self.assertEqual(out["percentage_as_count"]["summary"], (0.13, 0.03, 0.23))
        self.assertEqual(out["percentage_as_percentage"]["summary"], (0.27, 0.19, 0.36))
        for variant in [
            (*TABLE[:3], (23, 1276), *TABLE[4:]),
            [(round(x), n) for x, n in TABLE],
        ]:
            result = replay(variant, as_events=True)
            self.assertEqual(tuple(result["rows"]), PLOT)
            self.assertEqual(result["summary"], (0.13, 0.03, 0.23))
        with self.assertRaises(ValueError):
            replay([(110, 120), (1, 2)], as_events=True)

    def test_glmm_against_published_heterogeneity_and_second_panel(self):
        out = sensitivity()
        self.assertEqual(out["raw_total"], [966, 3470])
        self.assertEqual(out["raw_after_omission"], [943, 3063])
        for rows, name, reported in [
            (PANEL_A, "as_plotted", (0.20, 0.08, 0.43, 1.2677)),
            (PANEL_B, "comparison_panel", (0.35, 0.18, 0.56, 0.3715)),
        ]:
            actual = out[name]
            self.assertEqual(
                tuple(
                    round(actual[k], 4 if k == "variance" else 2)
                    for k in ("estimate", "lower", "upper", "variance")
                ),
                reported,
            )
            finer = fit(rows, steps=768)
            for k in actual:
                self.assertAlmostEqual(actual[k], finer[k], places=7)
        self.assertAlmostEqual(out["omit_each"][1]["estimate"], 0.2840622, places=6)
        self.assertAlmostEqual(out["table_instead"]["estimate"], 0.2049385, places=6)
        with self.assertRaises(ValueError):
            fit([(0, 2), (1, 2)])

    def test_bibliographic_total_is_not_a_person_identifier(self):
        self.assertEqual(sample("PD = 49 (17 PD-F and 32 PD-NF), HC = 25"), (49, 25))
        self.assertEqual(sample("GWI = 80, CFS = 38, HC = 31"), (80, 38, 31))
        with self.assertRaises(ValueError):
            sample("mean age 62, HC = 24")
        a = {"x": (16, 17), "y": (15, 13)}
        b = {"x": (16, 17), "z": (15, 13)}
        self.assertEqual(combine([a, b])["one_per_reference"], 89)
        with self.assertRaises(ValueError):
            combine([a, {"x": (16, 18)}])
