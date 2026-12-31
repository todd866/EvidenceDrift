import unittest
from collections import Counter
from itertools import combinations
from math import comb

from ajvide import FISH, KIN, MATERNAL, WITHIN, allocations, fisher, occupancy


class Checks(unittest.TestCase):
    def test_positions(self):
        for sizes in [[2, 2, 3], [2, 3, 3]]:
            slots = [-1] * 5 + [j for j, n in enumerate(sizes) for _ in range(n)]
            for k in range(len(slots) + 1):
                expected = Counter(len(set(x) - {-1}) for x in combinations(slots, k))
                self.assertEqual(expected, occupancy(sizes, k, 5))

    def test_fisher(self):
        odds, p = fisher(16)
        self.assertAlmostEqual(p, (comb(22, 6) * 54 + comb(22, 7)) / comb(76, 7))
        self.assertEqual(round(odds, 3), 18.964)

    def test_kin(self):
        options = list(allocations())
        self.assertEqual(len(options), 6 * comb(7, 2) * comb(5, 2) * 3 * 2)
        self.assertEqual(len(MATERNAL & WITHIN), 1)
        self.assertEqual(sum(m <= KIN for m in options), 4)
        # Direct search over all possible fixed sets of extra links.
        settings = Counter(allocations(True))
        for k, best in enumerate((2, 2, 4)):
            self.assertEqual(
                max(
                    sum(n for e, n in settings.items() if e <= KIN.union(add))
                    for add in combinations(set(combinations(range(10), 2)) - KIN, k)
                ),
                best,
            )

    def test_fish(self):
        teeth = [n for area in FISH for group in area for n in group]
        self.assertEqual((len(teeth), sum(teeth), teeth.count(1)), (17, 67, 4))
