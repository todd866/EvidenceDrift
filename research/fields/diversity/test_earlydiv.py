from pathlib import Path
import os
import unittest
import numpy as np
from earlydiv import read, leave_one


class Diversity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.early, (cls.a, _), (cls.b, _), (cls.late, _) = read(Path(os.environ['HUB_DIR']))

    def test_table(self):
        np.testing.assert_allclose(self.early[:, [0, -1]], [[6.27361, 8.18592], [5.96167, 7.55568]])
        self.assertEqual(self.b.shape, (13, 22))

    def test_deletion(self):
        for i in range(22):
            np.testing.assert_allclose(leave_one(self.a)[:, i], np.delete(self.a, i, 1).mean(axis=1))

    def test_order(self):
        self.assertTrue((self.early.max(axis=0) < self.a.min(axis=0)).all())
        self.assertTrue((self.late[1] > self.late[0]).all())
