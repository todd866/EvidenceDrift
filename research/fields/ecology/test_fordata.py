from itertools import permutations
import unittest
import numpy as np
from fordata import best, limit, shortest, sphere


class Routes(unittest.TestCase):
    def test_enumeration(self):
        rng = np.random.default_rng(907)
        for _ in range(32):
            a = rng.integers(10, 121, (6, 6))
            d = np.triu(a, 1) + np.triu(a, 1).T
            d[0, 1] = d[1, 0] = 125
            sizes = rng.integers(1, 10, 6)
            routes = []
            for n in range(5):
                for stops in permutations(range(2, 6), n):
                    legs = [d[i, j] for i, j in zip((0,) + stops, stops + (1,))]
                    routes.append(
                        (
                            max(legs),
                            sum(legs),
                            min((sizes[i] for i in stops), default=np.inf),
                        )
                    )
            self.assertEqual(
                limit(d, sizes), max((s for m, t, s in routes if m <= 100), default=0)
            )
            for threshold in (1, 5, 10):
                pairs = [(m, t) for m, t, s in routes if s >= threshold]
                self.assertEqual(
                    best(d, sizes, threshold)[:3],
                    (min(t for m, t in pairs), *min(pairs)),
                )

    def test_inclusive(self):
        d = np.array([[0, 120, 100], [120, 0, 100], [100, 100, 0]])
        allowed = np.ones(3, bool)
        self.assertEqual(shortest(d, allowed, 100), (200, [0, 2, 1]))
        self.assertEqual(shortest(d, allowed, 99), (np.inf, []))

    def test_latitude(self):
        a, b = sphere(np.array([0, 240]), np.array([0, 0]))
        self.assertAlmostEqual(
            12742 * np.arcsin(np.linalg.norm(a - b) / 2), 6371 * np.pi / 180
        )
