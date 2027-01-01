import os, unittest, zipfile
from pathlib import Path
import numpy as np
from dibab import positions, survey, ages, gap


class TestSurvey(unittest.TestCase):
    def setUp(self):
        self.z = zipfile.ZipFile(Path(os.environ["HUB_DIR"]) / "dibab.zip")
        self.addCleanup(self.z.close)

    def test_positions(self):
        a, g, _ = survey(self.z)
        p = positions()
        for key, label, tol in [("Base", "BASE", 2), ("DCalc", "D_CALC 1 FLOOR", 4)]:
            self.assertLess(np.linalg.norm(a[g == label, :2].mean(0) - p[key]), tol)
        self.assertGreater(np.linalg.norm(a[:, :2] - p["OSL"], axis=1).min(), 284)

    def test_heights(self):
        a, g, _ = survey(self.z)
        for group, n, mean, sd in [("FLOOR", 17, 4.13, 0.19), ("ROOF", 21, 4.94, 0.07)]:
            v = a[g == "D_CALC 1 " + group]
            self.assertEqual(len(v), n)
            np.testing.assert_allclose(v[:, 2] - v[:, 3], 0.216)
            self.assertEqual(
                (round(v[:, 3].mean(), 2), round(v[:, 3].std(ddof=1), 2)), (mean, sd)
            )

    def test_intervals(self):
        rows = list(ages(self.z))
        self.assertEqual(len(rows), 4)
        for _, center, _, _, _, lo, hi, a, b in rows:
            self.assertTrue(lo < a < b < hi)
            self.assertLessEqual(abs(center - (lo + hi) / 2), 20)
        self.assertEqual(rows[-1][3:], (16900, 50, 19490, 19975, 19572, 19829))

    def test_extrema(self):
        series = np.array([[0, 1], [1, 4], [2, 1], [3, 5], [4, 1]])
        self.assertEqual(gap(series, (2500, 3500), (0, 2000), 1, False), (-1, 4))
