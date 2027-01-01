import os
import unittest
from pathlib import Path

import numpy as np

from rozel import proportion, read, spread


class Tests(unittest.TestCase):
    def test_pairs(self):
        a, p, age, c = read(Path(os.environ["HUB_DIR"]))
        self.assertEqual(list(age[3]), [54, 42, 9])
        self.assertEqual(list(c[:, 0]), [39, 21, 100, 105])
        self.assertEqual(p["B2"][0], p["C1"][0])
        for x, n in [
            (np.stack(list(a.values())), 3),
            (
                np.stack(
                    [v for k, v in p.items() if k[0] in "ABC" and np.isfinite(v).all()]
                ),
                6,
            ),
        ]:
            self.assertEqual(
                sum((x[:, 0] >= 162.5 / 6.54) != (x[:, 1] >= 0.43 * 162.5 / 6.54)), n
            )

    def test_spread(self):
        for low, high in [(9.8, 13.7), (25.1, 29.5)]:
            e = spread([low, high])
            self.assertAlmostEqual(low / (1 - e), high / (1 + e))

    def test_inverse(self):
        for adults in [0.1, 0.5, 0.75]:
            for y in [1, 4, 8]:
                observed = (adults * 0.75 + (1 - adults) * y * 0.03) / (
                    adults + (1 - adults) * y
                )
                self.assertAlmostEqual(proportion(observed, 0.75, 0.03, y), adults)
