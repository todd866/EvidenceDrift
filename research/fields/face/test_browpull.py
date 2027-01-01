import os
import unittest
from itertools import product
from pathlib import Path

from browpull import bounds, contrast, curves, forces


class TestPull(unittest.TestCase):
    def test_bounds(self):
        for x in ([4, 4, 3, 7, 9], [7, 8, 7, 11, 10]):
            r = [
                contrast([a + b for a, b in zip(x, d)])
                for d in product((-1, 1), repeat=5)
            ]
            self.assertEqual(bounds(x, 1), (min(r), max(r)))

    def test_scale(self):
        self.assertEqual(contrast([3, 5, 4, 9, 10]), contrast([6, 10, 8, 18, 20]))

    @unittest.skipUnless(
        "BROWPULL_DATA" in os.environ, "use replay to fetch source files"
    )
    def test_paths(self):
        root = Path(os.environ["BROWPULL_DATA"])
        a, b, c = curves((root / "s15").read_bytes())
        self.assertEqual([round(x[11]) for x in (a, b, c)], [625, 470, 547])
        self.assertAlmostEqual(forces(root / "s5")[1] - forces(root / "s5")[0], 130.23)
