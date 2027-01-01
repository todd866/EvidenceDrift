import unittest
from collections import Counter
from itertools import combinations, product

from wornsize import distribution, points, shape, square_test, stratified


def row(width, mark, square):
    r = [None] * 32
    r[2:6] = [square, 1, 1, 1]
    r[9] = width
    r[11] = 10
    r[23] = "Y" if mark else ""
    return r


class Wear(unittest.TestCase):
    def test_tied_distributions(self):
        for v in product(range(3), repeat=4):
            for k in range(5):
                brute = Counter()
                for subset in combinations(range(4), k):
                    a = [x for i, x in enumerate(v) if i in subset]
                    b = [x for i, x in enumerate(v) if i not in subset]
                    brute[points(a, b)] += 1
                self.assertEqual(distribution(v, k), brute)

    def test_two_groups(self):
        rows = [row(w, w == 3, j) for w in [1, 2, 3] for j in [1, 2]]
        k, n, score, p = stratified(rows, 23, (2,))
        self.assertEqual((k, n, score), (2, 4, 1))
        self.assertAlmostEqual(p, 2 / 9)
        self.assertEqual(square_test(rows), (2, 2, 0, 0.5))

    def test_tie(self):
        self.assertEqual(square_test([row(3, True, 1), row(3, False, 1)]), (1, 0, 0, 1))

    def test_correction(self):
        r = row(10.01, True, 1)
        self.assertEqual(shape(r, 1), 1)
        self.assertLess(shape(r, 2), 1)
