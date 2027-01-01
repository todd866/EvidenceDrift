import unittest
from pathlib import Path
import numpy as np
from gulfsill import spill


class Threshold(unittest.TestCase):
    def test_isolated(self):
        z = np.array([[-90, -70, -100], [1, -82, -99], [-99, -83, -98]], float)
        self.assertEqual(spill(z, (0, 2), 1)[0, 0], -70)
        self.assertEqual(spill(z, (0, 2), 2)[0, 0], -82)

    def test_source(self):
        out = Path('gulfsill.txt').read_text()
        self.assertIn('[-100.0, -83.0, -82.0, -82.0, -64.0, -64.0, -59.0]', out)
        self.assertEqual(out.count('sid 1 reported'), 3)
