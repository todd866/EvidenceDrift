from pathlib import Path
import os, unittest
from ostuni import gap, windows, exterior, bp

root = Path(os.environ["HUB_DIR"])


class Tests(unittest.TestCase):
    def test_chronology(self):
        d, (o, u, t) = windows(root)
        self.assertEqual([gap(b, a)[0] for a, b in d.values()], [830, 977, 900])
        self.assertEqual(gap(o, u), (261, 1310))
        self.assertEqual(gap(o, bp(26339, 25779, 1950)), (-857, 80))

    def test_context(self):
        rows = exterior(root)
        self.assertEqual(
            [(v, s) for v, u, s in rows if u == "us9"], [(9.5, "perforée")]
        )
        self.assertEqual(sum(u == "sans contexte" for _, u, _ in rows), 4)


class Coast(unittest.TestCase):
    def test_inland_depression(self):
        from ostunishore import marine, distance
        import numpy as np

        z = np.array([[-2, 1, -1], [-1, 0, 1]])
        self.assertEqual(marine(z, -1, [(0, 0)]).sum(), 2)
        self.assertEqual(marine(z, 0, [(0, 0)]).sum(), 3)
        self.assertAlmostEqual(distance(0, 0, 0, 1), 111.195, places=3)
