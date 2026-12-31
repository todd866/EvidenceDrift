from itertools import combinations
from pathlib import Path
import unittest

import numpy as np
from maras import common, calibrate


class Context(unittest.TestCase):
    def test_pair(self):
        for a, b in combinations([(35880, 280), (35420, 260), (34560, 240)], 2):
            q, _ = common([a, b])
            self.assertAlmostEqual(q, (a[0]-b[0])**2 / (a[1]**2+b[1]**2))

    def test_linear(self):
        curve = np.array([[0, 0, 3], [100, 100, 3]])
        t = np.arange(101)
        p = calibrate(50, 4, curve, t)
        self.assertAlmostEqual(p.sum(), 1)
        self.assertAlmostEqual(p @ t, 50)
        self.assertAlmostEqual(p @ (t-50)**2, 25)

    def test_subsets(self):
        lines = Path(__file__).with_name("maras.txt").read_text().splitlines()
        ages = {a[0]: (int(a[2]), int(a[3])) for a in map(str.split, lines)
                if a[1] == "4.2" and a[0] != "level"}
        self.assertEqual(len(ages), 4)
        for k, expected in [(2, 90), (3, 1130), (4, 2720)]:
            spans = [max(a for a, b in group)-min(b for a, b in group)
                     for group in combinations(ages.values(), k)]
            self.assertEqual(min(spans), expected)
