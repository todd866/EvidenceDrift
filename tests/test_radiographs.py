import unittest
from importlib.util import find_spec

if not all(find_spec(m) for m in ("numpy", "PIL", "scipy")):
    raise unittest.SkipTest("Image checks require numpy, scipy and Pillow")

import numpy as np
from evaluation.radiographs import audit, compare, sensitivity


class RadiographTests(unittest.TestCase):
    def test_label_changes_and_offset(self):
        rng = np.random.default_rng(21)
        panels = {str(i): rng.normal(size=(139, 278)) for i in range(9)}
        panels["6"][25:107, 10:268] = 2 * panels["1"][25:107, 10:268] - 23
        rows = compare(panels)
        self.assertEqual(len(rows), 36)
        self.assertEqual(rows[0]["pair"], ["1", "6"])
        for metric in ("raw", "detail", "horizontal_difference"):
            self.assertEqual(rows[0][metric], 1)
        self.assertLess(rows[1]["detail"], 0.1)

    def test_unknown_image(self):
        with self.assertRaises(ValueError):
            audit(b"unverified")

    def test_sensitivity(self):
        result = sensitivity()
        self.assertAlmostEqual(result["two_sided_fisher_2_of_10_vs_0_of_9"], 9 / 19)
        self.assertAlmostEqual((1 - result["one_sided_95_upper_0_of_9"]) ** 9, 0.05)
