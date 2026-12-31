import unittest
import numpy as np
from landings import rounded, law, duration


class Checks(unittest.TestCase):
    def test_rounding(self):
        x, p = rounded(25, 27.5)
        np.testing.assert_array_equal(x, [25, 26, 27])
        np.testing.assert_allclose(p, [0.2, 0.4, 0.4])

    def test_final(self):
        counts, _, last = law()
        corrected = law(repair=True)[0]
        self.assertAlmostEqual((corrected - counts) @ np.arange(len(counts)), last[25])
        # Every two-episode schedule must finish in a single draw,
        # at either the full remainder or exactly 25 short.
        prob = 0.0
        for n, w in zip(*rounded(650, 775)):
            x, p = rounded(25, n / 2)
            prob += w * (p @ (1.5 / (n - x - 25)))
        self.assertAlmostEqual(prob, counts[2])

    def test_duration(self):
        p = duration([0, 0, 0, 1.0], 90)
        self.assertAlmostEqual(p.sum(), 1)
        self.assertAlmostEqual(p @ np.arange(len(p)), 182)
        np.testing.assert_allclose(p[:365], p[:365][::-1], atol=1e-14)
