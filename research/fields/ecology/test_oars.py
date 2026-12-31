import unittest
from itertools import product

import numpy as np
from scipy.sparse.csgraph import shortest_path

from oars import effective, graph_parts, journeys, statistics


class Tests(unittest.TestCase):
    def test_clock(self):
        for f, r in [(4, 2), (3.9, 2.6), (4, 4)]:
            self.assertAlmostEqual(2 * 7 / effective(f, r), 7 / f + 7 / r)

    def test_water_and_delay(self):
        land = np.array([[1, 0, 0, 1]], bool)
        parts = graph_parts(land, ~land, 1)
        dx = np.cos(np.deg2rad(35))
        foot, boat = journeys(parts, {0: {0}}, [3], 2, 1)
        self.assertTrue(np.isinf(foot[0, 0]))
        self.assertAlmostEqual(boat[0, 0], dx + 2 * dx / 2 + 1)
        self.assertTrue(
            np.isinf(journeys(parts, {0: {0}}, [3], 2, 1, [True, False])).all()
        )

    def test_cannot_relaunch(self):
        land = np.array([[1, 0, 1, 0, 1]], bool)
        self.assertTrue(
            np.isinf(journeys(graph_parts(land, ~land, 1), {0: {0}}, [4], 2, 0)).all()
        )

    def test_corners(self):
        land = np.eye(2, dtype=bool)
        self.assertTrue(
            np.isinf(
                journeys(graph_parts(land, ~land, 1, True), {0: {0}}, [3], 1, 0)[0]
            ).all()
        )

    def test_enumerated_crossings(self):
        # Independent all-pairs calculation on a small mosaic. Explicitly
        # try every pair of shore crossings for each start and endpoint.
        land = np.array([[1, 1, 1, 1], [1, 0, 1, 0], [1, 0, 0, 1], [0, 0, 1, 1]], bool)
        parts = graph_parts(land, ~land, 0.5)
        starts = np.flatnonzero(land)
        cost = np.zeros((land.size, land.size))
        contacts = []
        for i, j in product(range(land.size), repeat=2):
            r, c = divmod(i, 4)
            y, x = divmod(j, 4)
            if abs(r - y) + abs(c - x) != 1:
                continue
            length = 0.5 if y != r else 0.5 * np.cos(np.deg2rad(35))
            if land.flat[i] == land.flat[j]:
                cost[i, j] = length
            elif land.flat[i]:
                contacts.append((i, j, 0.75 * length + 0.5))
        d = shortest_path(cost)
        for source in starts:
            f, b = journeys(parts, {1: {source}}, starts, 2, 1)
            np.testing.assert_allclose(f[0], d[source, starts])
            for v, k in zip(b[0], starts, strict=True):
                expected = min(
                    d[source, i] + c + d[j, p] / 2 + e + d[q, k]
                    for (i, j, c), (q, p, e) in product(contacts, repeat=2)
                )
                self.assertAlmostEqual(v, expected)

    def test_backups(self):
        d = np.array([[[1, 20, 20], [20, 20, 20]], [[20, 2, 1], [2, 1, 20]]])
        got = statistics(d, np.array([1.0, 2.0, 3.0]), 5)
        np.testing.assert_allclose(got, [1, 6, 3, 2, 50, 100, 500 / 6, 50, 1])
