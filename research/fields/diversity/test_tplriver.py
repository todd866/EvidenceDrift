import unittest
from types import SimpleNamespace
import numpy as np
from tplriver import routes, shelters


class TestRiver(unittest.TestCase):
    def test_shelters(self):
        self.assertEqual([shelters(n, 30) for n in (0, 30, 30.1, 60, 538.223)], [0, 0, 1, 1, 17])

    def test_exit(self):
        # Wet depression at NW corner has no edge connection to SE ocean.
        z = np.array([[-1, 1, 1], [1, 1, -2]])
        f = SimpleNamespace(idxs_ds=np.array([0, 2, 5, 0, 3, 5]))
        d = np.arange(6).reshape(2, 3)
        direct, sea, length, keep = routes((z, d, np.arange(3), np.arange(2), f, None), 0, np.array([1, 4]))
        self.assertEqual(direct, 5)
        self.assertFalse(sea[0, 0])
        self.assertEqual(keep.tolist(), [True, False])
        self.assertAlmostEqual(length[0], 222.39, places=2)
