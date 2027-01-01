import unittest
from itertools import combinations, product

from shellsize import extremes, loss, score, tie_mean


class TestBounds(unittest.TestCase):
    def test_ties(self):
        self.assertEqual(score([1, 2, 3], [2]), 0.5)

    def test_exhaustive(self):
        x = [2, 3, 4]
        y = [1, 3, 4]
        vals = [
            score([2, a, b], y + [c]) for a, b, c in product([3, 5], [4, 6], [1, 8])
        ]
        low, high = extremes(x, [True, False, False], y, 1)
        self.assertAlmostEqual(low, min(vals))
        self.assertAlmostEqual(high, max(vals))

    def test_loss(self):
        for x in ([1, 2, 3], [5, 6], [2, 2, 4]):
            for y in product([1, 2, 3], repeat=4):
                first = min(
                    k
                    for k in range(5)
                    if any(
                        score(x, [10 if j in s else v for j, v in enumerate(y)] + [10])
                        <= 0.5
                        for s in combinations(range(4), k)
                    )
                )
                self.assertEqual(loss(x, y, 5), first)

    def test_mean(self):
        self.assertEqual(tie_mean([3, 5], [1, 3], 2), 6)
