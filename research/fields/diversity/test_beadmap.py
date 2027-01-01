import os
import unittest
from pathlib import Path

from beadmap import book, jac, matrix


class Audit(unittest.TestCase):
    def test_similarity(self):
        self.assertEqual(jac({1, 2}, {2, 3}), 1 / 3)
        self.assertEqual(jac({1}, {2}), 0)

    def test_twins(self):
        b = book(Path(os.environ["HUB_DIR"]), 4)
        a = matrix(b["Burials_Full"])
        x, y = [a["Krems-Wachtberg 1" + i] for i in "AB"]
        self.assertEqual((len(x), len(y), jac(x, y)), (1, 2, 0))
        s = matrix(b["Burials combined"])
        self.assertEqual(
            set.union(*(v for i, v in a.items() if i.startswith("Barma Grande "))),
            s["Barma Grande"] | {"Cysp"},
        )
