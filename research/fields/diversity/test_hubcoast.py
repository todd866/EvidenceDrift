import os
from pathlib import Path
import unittest
import numpy as np
from hubcoast import inputs, counts, scenarios, distance


class Coast(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.names, cls.data, cls.z, cls.series = inputs(Path(os.environ["HUB_DIR"]))
        cls.maps = scenarios(cls.data, cls.z, cls.series, True)

    def test_membership(self):
        age, y, x, s, m = self.data.T
        self.assertEqual(
            counts((age > 0) & (m == 0), s, self.maps["central"], 100),
            [(9, 78), (8, 66), (8, 54)],
        )
        self.assertEqual(
            counts(m == 1, s, self.maps["central"], 100),
            [(41, 369), (37, 350), (37, 288)],
        )

    def test_prior_gap(self):
        age, y, x, s, m = self.data.T
        for k in ("lower", "central", "upper"):
            self.assertGreater(self.maps[k][(age > 20000) & (m == 0)].min(), 200)
            self.assertGreater(self.maps[k][(age > 0) & (m == 0) & (s == 1)].min(), 200)
        self.assertLess(self.maps["0"][(age > 20000) & (m == 0)].min(), 100)

    def test_external(self):
        d = distance(self.z, -80, np.array([[45.003, 34.404], [37.35, -3.8]]), True)
        np.testing.assert_allclose(d, [39.2, 78], atol=0.1)
