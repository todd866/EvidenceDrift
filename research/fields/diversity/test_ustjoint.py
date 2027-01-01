import unittest
import numpy as np
from ustjoint import select, windows, D
from ustspan import gain


class Joint(unittest.TestCase):
    def test_bins(self):
        np.testing.assert_allclose(windows(D), 0.002045 + np.arange(980) * 0.0001)
        np.testing.assert_allclose(windows(np.stack([D, 2 * D]))[1], windows(D) * 2)

    def test_filter(self):
        rows = [
            np.ones(121) / 110,
            np.ones(126) / 140,
            np.r_[np.ones(120) * 0.0001, np.ones(1) * 1.09],
        ]
        weak, matched, counts = select(rows)
        np.testing.assert_array_equal(weak, [True, True, False])
        np.testing.assert_array_equal(matched, [True, False, False])
        np.testing.assert_array_equal(counts, [121, 126, 121])
        for i, row in enumerate(rows):
            self.assertEqual(weak[i], gain(row[None, :])[0] <= 1.63)

    def test_subtraction(self):
        import os
        from ustjoint import omit, Panel

        lib = os.environ["SITE_LIB"]
        rng = np.random.default_rng(132)
        pos = [4 * i + np.sort(rng.uniform(0, 0.15, 1600)) for i in range(3)]
        g = [rng.integers(0, 3, size=len(p)) for p in pos]
        full = Panel(np.concatenate(pos), lib)
        curves = omit(
            full, [Panel(p, lib) for p in pos], np.concatenate(g), [len(p) for p in pos]
        )
        for k in range(3):
            keep = [i for i in range(3) if i != k]
            ref = Panel(np.concatenate([pos[i] for i in keep]), lib)
            np.testing.assert_array_equal(
                curves[k], ref.cov(np.concatenate([g[i] for i in keep]))
            )
