import os
from pathlib import Path
import unittest
from hubsim import setup, recipe, hazard, inputs, kos, simulate, np

root = Path(os.environ["HUB_DIR"])


class Checks(unittest.TestCase):
    def test_labels(self):
        tab, shares = inputs(root)
        self.assertLess(shares[:, 1].max(), 0.038)
        for m in (1, 2):
            for t in (41000, 42000, 43000):
                d, v = setup(root, m, t)
                bad = [k for k in tab if not np.allclose(recipe(d, k), tab[k])]
                self.assertEqual(bad, ["WEA_BEA_EEA_b", "WEA_BEA_EEA_c"])
                self.assertTrue(np.allclose(recipe(d, bad[0]), tab[bad[1]]))
                self.assertTrue(np.allclose(recipe(d, bad[1]), tab[bad[0]]))
                self.assertGreater(kos(d, v)[0], kos(d, v)[1])

    def test_growth(self):
        d, v = setup(root, 2)
        a, b = v["t_BEA2WEA"], v["t_BEA_split"]
        before = kos(d, v)
        _, end, p = hazard(d, a, b)
        self.assertAlmostEqual(end, 31.932, places=3)
        d["BEA"].growth_rate = v["r_BEA"]
        _, end, q = hazard(d, a, b)
        self.assertAlmostEqual(end, 500)
        self.assertTrue(0.559 < p - q < 0.56)
        np.testing.assert_array_equal(before, kos(d, v))

    def test_genealogy(self):
        d, v = setup(root, 2)
        _, shares = inputs(root)
        y = simulate(d, v, shares, 861, 2048)
        self.assertGreater(y[:, 8].mean(), 0.98)
        np.testing.assert_allclose(
            y[:, :8].mean(0).reshape(2, 4),
            kos(d, v)[:, None] * shares[:, 0],
            atol=0.025,
        )
