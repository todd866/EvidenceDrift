import os
import unittest
from pathlib import Path

import numpy as np

from gradients import bins, ink, load, summary


class Checks(unittest.TestCase):
    def test_summary(self):
        v, a, x, y = load(Path(os.environ["HUB_DIR"]))
        self.assertEqual(v, [0.690, 0.729, 0.0032, 0.0049, 0.0153])
        r, d = summary(v)
        self.assertAlmostEqual(r, 1 - 0.271 / 0.31)
        self.assertAlmostEqual(d * 0.0049 / 1000, 0.0153)
        self.assertLess(max(abs(np.polyval(x, [313, 2692]) - [0, 20])), 0.01)
        self.assertLess(
            max(abs(np.polyval(y, [912, 82]) - [0, 0.12])), 0.12 / (912 - 82)
        )
        p = [bins(z, 1, 0) for z in ink(a, x, y, 15)]
        for table, k in zip(p[1:], [7, 4, 3]):
            shared = p[0].keys() & table.keys()
            self.assertEqual(len(shared), k)
            self.assertTrue(all(table[i][1] > p[0][i][1] for i in shared))

    def test_bins(self):
        data = (np.repeat([0.9, 1, 2.1], [100, 99, 101]), np.arange(300))
        self.assertEqual(set(bins(data, 1, 0)), {0, 2})
        self.assertEqual(bins(data, 1, 0)[0][1], 49.5)
