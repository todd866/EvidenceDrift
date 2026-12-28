import unittest

from evaluation.two_years import PANELS, compatible, fit, inputs, replay


class TestTwoYears(unittest.TestCase):
    def test_model_contrast(self):
        for key, expected, random, heterogeneity in (
            ("any", "common", (0.41868, 0.28371, 0.56702), 98.55),
            ("work", "common", (0.20553, 0.05819, 0.51996), 94.52),
            ("dyspnoea", "dl", (0.10073, 0.04277, 0.21923), 96.21),
        ):
            with self.subTest(panel=key):
                r = replay(PANELS[key])
                self.assertEqual(r["matches"], [expected])
                self.assertEqual(tuple(round(x, 5) for x in r["dl"][:3]), random)
                self.assertEqual(round(r["i2"], 2), heterogeneity)

    def test_inference_is_conditional(self):
        self.assertEqual(inputs(PANELS["work"][0]), ((56, 494),))
        self.assertEqual(inputs(PANELS["work"][0], 493), ())
        with self.assertRaises(ValueError):
            replay(PANELS["work"], 493)
        with self.assertRaises(ValueError):
            inputs((0.1, 0.2, 0.3, 0))
        # One perturbed Z must defeat an otherwise exact match.
        r = PANELS["any"][-1]
        self.assertFalse(compatible((*r[:3], r[-1] + 0.001), r))
        self.assertTrue(
            compatible((0.4375, 0.225, 0.676, -0.499), PANELS["dyspnoea"][0])
        )

    def test_no_heterogeneity(self):
        r = fit([(10, 50), (10, 50)])
        self.assertEqual(r["tau2"], 0)
        self.assertEqual(r["common"], r["dl"])
