import unittest
from itertools import combinations
from math import comb

from chenega import NEW, OLD, coverage, overlap, profiles


def attainable(n, counts):
    # For each possible running intersection size, count arrangements
    # after adding the next column of a binary table.
    states = {n: 1}
    total = 1
    for c in counts:
        following = {}
        total *= comb(n, c)
        for k, ways in states.items():
            for j in range(min(c, k) + 1):
                count = comb(k, j) * comb(n - k, c - j) * ways
                if count:
                    following[j] = following.get(j, 0) + count
        assert sum(following.values()) == total
        states = following
    return min(states), max(states)


class Chenega(unittest.TestCase):
    def test_tables(self):
        for row, counts, extra in [
            (OLD, [14, 3, 4, 13, 13], 12),
            (NEW, [14, 14, 15, 14, 11], 14),
        ]:
            self.assertEqual(profiles(row)[1], attainable(row[0], counts))
            self.assertEqual(profiles(row)[2], attainable(row[0], counts + [extra]))
        self.assertEqual(attainable(15, [14, 14, 15, 14, 11, 13, 10]), (1, 10))

    def test_small(self):
        for k in combinations(range(7), 3):
            self.assertEqual(overlap(6, k), attainable(6, k))

    def test_coverage(self):
        for n in range(14, 26):
            old, new = coverage(n, 17, 3, 8)
            self.assertEqual(new > old, n <= 20)
