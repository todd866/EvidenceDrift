import unittest
from dataclasses import replace

from evaluation.gastric import ROWS, denominator, pool, report


class GastricReview(unittest.TestCase):
    def test_accounts(self):
        self.assertEqual(len({r.ref for r in ROWS}), 6)
        self.assertEqual(denominator(ROWS), (591077, 587114))
        self.assertEqual(denominator(ROWS[4:6]), (14749, 10786))
        with self.assertRaises(ValueError):
            denominator([ROWS[4], replace(ROWS[5], exposed=3962)])
        self.assertEqual(
            denominator([replace(r, shared=None) for r in ROWS[4:6]]), (14749, 14749)
        )

    def test_forest(self):
        results = report()
        self.assertEqual(
            results["minimum_events"], {"28": 743697, "30": 2135}
        )
        self.assertEqual(
            [round(x, 3) for x in results["crude_risk_ratios"]], [0.567, 0.541]
        )
        s = results["sensitivity"]
        x = s["as_plotted"]
        self.assertTrue(x["shares_arm"])
        for k, v in {"ratio": 0.763, "lo": 0.642, "hi": 0.905, "i2": 0.925}.items():
            self.assertAlmostEqual(x[k], v, delta=0.001)
        for k in (
            "one_active_control",
            "other_active_control",
            "omit_shared_comparisons",
        ):
            self.assertLess(s[k]["hi"], 1)
            self.assertFalse(s[k]["shares_arm"])
        self.assertGreater(s["also_omit_cumulative"]["hi"], 1)
        self.assertEqual(s["use_only"]["units"], {"use": 3})
        self.assertGreater(s["use_only"]["hi"], 1)
        with self.assertRaises(ValueError):
            pool(ROWS[:1])
