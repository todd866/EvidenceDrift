import unittest
from itertools import product
from channels import GROUPS, CANOE, gap, compare


class Channels(unittest.TestCase):
    def test_strict_separation(self):
        for scores in product(range(3), repeat=5):
            records = list(zip(GROUPS, scores, [0] * 5))
            _, _, wins, n, d = compare(records)
            self.assertEqual(d, gap(list(zip(GROUPS, scores)), CANOE))
            self.assertEqual(wins == n, d > 0)

    def test_repeat(self):
        rows = [("Yamana", 4, 1), ("Haush", 2, 3), ("Selknam", 0, 1)]
        self.assertEqual(compare(rows + rows[:1]), (2, 2, 4, 4, 2))
        self.assertEqual(compare(rows, CANOE | {"Haush"}), (2, 1, 2, 2, 2))
