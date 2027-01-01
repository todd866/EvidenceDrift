import os
from pathlib import Path
import unittest
import numpy as np
from neandearly import read, critical, tail


class FitTests(unittest.TestCase):
    def test_grid(self):
        fits, _ = read(Path(os.environ["EARLY_FILE"]))
        for r in fits:
            a, b, s, t, w = r[5:10]
            x = np.linspace(0.30, 1, 70001)
            y = w * np.exp(-0.5 * ((x - a) / s) ** 2) + (1 - w) * np.exp(
                -0.5 * ((x - b) / t) ** 2
            )
            peaks = np.sum((y[1:-1] > y[:-2]) & (y[1:-1] > y[2:]))
            self.assertEqual(
                peaks, 1 + int(min(w, 1 - w) > critical((b - a) / s)), r[:2]
            )

    def test_reference(self):
        self.assertAlmostEqual(tail(3.84145882, 1), 0.05)
        self.assertAlmostEqual(tail(7.8147279, 3), 0.05)
        self.assertEqual(tail(-0.01, 3), 1)

    def test_direction(self):
        _, rows = read(Path(os.environ["EARLY_FILE"]))
        differences = [r for r in rows if r[0].startswith("Differences")]
        self.assertEqual(len(differences), 64)
        self.assertTrue(all(r[5] <= r[3] <= r[6] for r in differences))
