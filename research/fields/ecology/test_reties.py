import os
import unittest
from itertools import permutations
from random import Random

from friends import wave
from reties import coverage, swaps


def brute(first, later, kin):
    def link(i, j):
        return i == j or (i, j) in kin

    missing = first - later
    right = left = both = 0
    for i, j in missing:
        right += any(i == a and link(j, b) for a, b in later)
        left += any(link(i, a) and j == b for a, b in later)
        both += any(link(i, a) and link(j, b) for a, b in later)
    return len(first & later), len(missing), right, left, both


class Tests(unittest.TestCase):
    def test_substitute(self):
        self.assertEqual(
            coverage({(0, 1)}, {(2, 3)}, {(0, 2), (1, 3)}), (0, 1, 0, 0, 1)
        )
        self.assertEqual(
            coverage({(0, 1)}, {(0, 1), (2, 3)}, {(0, 2), (1, 3)}), (1, 0, 0, 0, 0)
        )

    def test_swap(self):
        edges = {(0, 2), (1, 3)}
        other = {(1, 2), (0, 3)}
        for mask, expected in [(edges, (edges, 0)), (edges | other, (other, 1))]:
            self.assertEqual(swaps(edges, mask, Random(19), 1), expected)
        self.assertEqual(swaps(edges, edges | other, Random(19), 2), (edges, 2))

    def test_random(self):
        rng = Random(169)
        for _ in range(100):
            args = [
                {x for x in permutations(range(9), 2) if rng.random() < 0.2}
                for _ in range(3)
            ]
            self.assertEqual(coverage(*args), brute(*args))

    @unittest.skipUnless(os.getenv("FRIENDS_DATA"), "needs upstream matrices")
    def test_real(self):
        data = [wave(year, os.environ["FRIENDS_DATA"]) for year in (2009, 2014, 2017)]
        pairs = set(permutations(set.intersection(*(d[0] for d in data)), 2))
        kin = set.union(*(d[3] for d in data))
        for col, expected in [(1, (29, 91, 47, 51, 81)), (2, (43, 207, 62, 74, 169))]:
            args = (
                data[0][col] & pairs - kin,
                data[2][col] & pairs,
                data[2][3] & pairs,
            )
            self.assertEqual(brute(*args), expected)
            self.assertEqual(coverage(*args), expected)
