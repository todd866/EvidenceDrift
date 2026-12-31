import unittest

import numpy as np
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist

from neighbours import local, scenarios
from shelfarea import ocean


class Tests(unittest.TestCase):
    def test_change(self):
        z = np.repeat(np.array([5, 4, 3, 2, 1, 0, -1])[:, None], 3, axis=1)
        _, _, best, worst, fixed, visible = scenarios(z, 1, [0, 2], 1, ocean(z, 1))
        self.assertEqual((best[0, 1], worst[0, 1]), (2, 4))
        self.assertTrue(np.isinf(fixed[0, 1]) and np.isinf(visible[0, 1]))

    def test_exhaustive_paths(self):
        rng = np.random.default_rng(576)
        for _ in range(10):
            z = rng.integers(-2, 5, (8, 9))
            z[-1] = -3
            seq = [-1, 0, 2]
            coords = np.indices(z.shape).reshape(2, -1).T
            dist = cdist(
                coords * [1, np.cos(np.deg2rad(35))],
                coords * [1, np.cos(np.deg2rad(35))],
            )
            edges = dist * (cdist(coords, coords) == 1)
            dry, ds, best, worst, fixed, visible = scenarios(z, 1, seq, 1, ocean(z, 3))
            work = []
            paths = []
            for h in seq:
                land = z.ravel() > h
                work.append(land & (dist[:, ocean(z, h).ravel()].min(1) <= 1))
                paths.append(
                    shortest_path(edges * land[:, None] * land[None, :], method="FW")
                )
            always = np.logical_and.reduce(work)
            reach = [np.where(mask, p, np.inf) for mask, p in zip(work, paths)]
            batches = np.array([p.min(1) for p in reach])
            np.testing.assert_allclose(batches.min(0), best.ravel())
            np.testing.assert_allclose(batches.max(0), worst.ravel())
            kept = np.max(
                [np.where(ocean(z, 3).ravel(), np.inf, p).min(1) for p in reach], axis=0
            )
            np.testing.assert_allclose(kept, visible.ravel())
            np.testing.assert_allclose(
                np.where(always, paths[-1], np.inf).min(1), fixed.ravel()
            )
            straight = np.max([dist[:, m].min(1) for m in work], axis=0).reshape(
                z.shape
            )
            for radius in (0, 1, 2, 3):
                sure, possible = local(
                    dry, dry & (ds <= 1), straight, worst, 1, radius, 5
                )
                feasible = reach[-1] <= 5
                for p in reach:
                    feasible &= (p <= 5) @ (dist <= radius)
                exact = feasible.any(1).reshape(z.shape)
                self.assertFalse((sure & ~exact).any() or (exact & ~possible).any())
