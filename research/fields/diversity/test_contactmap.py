import os
import unittest
from pathlib import Path

import numpy as np

import contactmap as m


class Check(unittest.TestCase):
    def test_windows(self):
        data, models, pairs = m.read(Path(os.environ["HUB_DIR"]))
        self.assertEqual({t for t, _ in pairs}, {100, 120, 140})
        core = [
            a for a in data.values() if min(a[b][0] for b in (m.C, m.V, m.D)) >= 1000
        ]
        self.assertEqual(len(core), 8)
        w = m.intersect(np.array([m.window(a) for a in core]))
        np.testing.assert_array_equal(w, [[86, 143], [98, 134], [79, 148]])
        self.assertFalse(m.inside(w[1], 98))
        self.assertFalse(m.inside(m.window(data["AR-30"])[0], 120))
        self.assertTrue(models[62][1][0] > 120 > models[63][1][0])

    def test_geometry(self):
        p = (32.67, 34.97)
        for t in (82, 84):
            limit = m.saturation(p, t, 60, 55)
            for offset in (-5, 1):
                low, high, *_ = m.displacement(p, limit + offset, t, 60, 55)
                self.assertGreaterEqual(high + 1e-8, low)
                if offset > 0:
                    self.assertAlmostEqual(low, high, places=7)
                else:
                    self.assertGreater(
                        high, m.displacement(p, limit + 1, t, 60, 55)[1] + 0.01
                    )
            with self.assertRaises(ValueError):
                m.displacement(p, t, t, 60, 55)
