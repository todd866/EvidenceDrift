import os, unittest
from pathlib import Path
import numpy as np
from mortuary import read, site, predict, losses


class Checks(unittest.TestCase):
    def test_hidden(self):
        loc = np.array(["a", "a", "b", "b", "c"])
        key = np.array(["y", "x", "x", "x", "x"])
        y = np.array([[0.0], [1.0], [0.0], [0.0], [1.0]])
        p, h = predict(loc, key, y)
        self.assertFalse(h[0])
        self.assertTrue(h[1])
        np.testing.assert_allclose(p[:2], 0.5)
        y[:2] = 1 - y[:2]
        np.testing.assert_allclose(p[:2], predict(loc, key, y)[0][:2])

    def test_support(self):
        n, x, g, r, p, _ = read(Path(os.environ["HUB_DIR"]))
        subset = np.isin(g, ["Věstonice", "Fournol", "Věstonice/Fournol"])
        self.assertEqual(sum(subset), 20)
        for zone in set(r[subset]):
            self.assertEqual(len(set(g[subset & (r == zone)])), 1)
        np.testing.assert_array_equal(x[:, :2].sum(1), p[:, 0] < 0)

    def test_ambiguity(self):
        names, x, g, r, *_ = read(Path(os.environ["HUB_DIR"]))
        s = site(names)
        y = x[:, :2].sum(1)
        for expected in [True, False]:
            reg, grp = losses(s, g, r, y)
            self.assertEqual(grp < reg, expected)
            y[s == "Reclau Viver GER-8"] = 1
