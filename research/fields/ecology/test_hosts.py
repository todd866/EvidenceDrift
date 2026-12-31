import unittest
from itertools import combinations, product
from hosts import rows, counts


class TestHosts(unittest.TestCase):
    def test_all(self):
        for a, b in product(range(10), range(4)):
            m = rows(a, b)
            people = [
                (i, j) for i, j in product(range(3), repeat=2) for _ in range(m[i][j])
            ]
            self.assertEqual(
                [
                    [
                        sum(i == r and ((j > i) - (j < i)) == s for i, j in people)
                        for s in (1, 0, -1)
                    ]
                    for r in (2, 1, 0)
                ],
                [[0, 7, 9], [1, 6, 1], [3, 1, 0]],
            )
            pairs = [
                (i - k) * (j - l)
                for (i, j), (k, l) in combinations(people, 2)
                if i != k
            ]
            c, d, t = counts(m)
            self.assertEqual(len(pairs), 224)
            self.assertEqual(
                (c, d, t),
                (sum(x > 0 for x in pairs), sum(x < 0 for x in pairs), pairs.count(0)),
            )
            self.assertEqual(c - d, 93 - 11 * a - 23 * b + a * b)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            rows(10, 0)
