import os
import unittest
from collections import Counter
from itertools import combinations, permutations
from random import Random

from friends import crosses, wave


def reference(eligible, before, after):
    result = Counter()
    for (i, x), (j, y) in combinations(eligible & before, 2):
        other = {(i, y), (j, x)}
        if other <= eligible and not other & before:
            result[len({(i, x), (j, y)} & after), len(other & after)] += 1
    return result


class Tests(unittest.TestCase):
    def test_cross(self):
        four = {(0, 2), (0, 3), (1, 2), (1, 3)}
        original = {(0, 2), (1, 3)}
        self.assertEqual(crosses(four, original, original)[0], {(2, 0): 1})
        self.assertEqual(crosses(four, original, four - original)[0], {(0, 2): 1})
        self.assertFalse(crosses(four - {(1, 2)}, original, original)[0])

    def test_random(self):
        rng = Random(87)
        for _ in range(50):
            nets = [
                {x for x in permutations(range(9), 2) if rng.random() < p}
                for p in (0.8, 0.3, 0.4)
            ]
            counts, inf = crosses(*nets)
            self.assertEqual(counts, reference(*nets))
            for z in range(9):
                remaining = reference({x for x in nets[0] if z not in x}, *nets[1:])
                self.assertEqual(
                    inf[z],
                    sum(
                        (i - j) * (n - remaining[i, j]) for (i, j), n in counts.items()
                    ),
                )

    @unittest.skipUnless(os.getenv("FRIENDS_DATA"), "requires published matrices")
    def test_panel(self):
        (r, a, b, k), (s, c, d, l), (t, e, _f, m) = [
            wave(y, os.environ["FRIENDS_DATA"]) for y in (2009, 2014, 2017)
        ]
        eligible = set(permutations(r & s & t, 2)) - k - l - m - a - c - d
        self.assertEqual(
            (
                len(eligible & b & e),
                len(eligible & b),
                len((eligible - b) & e),
                len(eligible - b),
            ),
            (13, 182, 50, 2388),
        )
        for pool, expect in [
            (eligible, (6937, 959, 481)),
            (eligible - {(j, i) for i, j in a | b | c | d}, (2057, 174, 159)),
        ]:
            h = reference(pool, b, e)
            self.assertEqual(h, crosses(pool, b, e)[0])
            self.assertEqual(
                (
                    h.total(),
                    sum(i * n for (i, j), n in h.items()),
                    sum(j * n for (i, j), n in h.items()),
                ),
                expect,
            )
