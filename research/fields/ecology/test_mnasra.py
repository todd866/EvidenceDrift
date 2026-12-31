import os
import unittest
from itertools import combinations

import mnasra as m


class Checks(unittest.TestCase):
    def test_shuffle(self):
        # Three choose two times four choose one, enumerate each allocation.
        values = [
            len(set(a) & {0}) + len(set(b) & {0, 1})
            for a in combinations(range(3), 2)
            for b in combinations(range(4), 1)
        ]
        self.assertEqual(
            m.exact([(3, 1, 2, 1), (4, 2, 1, 1)]),
            (sum(values) / 12, values.count(2) / 12),
        )

    def test_certificates(self):
        rows = m.read(os.environ["MNASRA_BOOK"])
        self.assertEqual(m.counts(rows), (272, 50, 47, 17))
        located = [z for z in rows if z[6] == "US8"]
        self.assertEqual(m.counts(located), (260, 48, 44, 16))
        for keys, expected, p in [
            ((), 8.12, 0.00150),
            ((2,), 9.17, 0.00301),
            ((16,), 9.93, 0.01110),
            ((2, 16), 13.41, 0.15748),
        ]:
            e, q = m.calc(located, keys)
            self.assertEqual((round(e, 2), round(q, 5)), (expected, p))
        sub = [z[3:6] for z in located if z[7] == "US-8b" and z[23] and z[31]]
        self.assertEqual((len(sub), len(m.packing(sub, 1))), (11, 5))
        points = [
            z[3:6] for z in rows if z[6] == "US8" and any(z[24:30]) and any(z[32:])
        ]
        self.assertEqual(len(points), 16)
        for cm, n in [(10, 14), (20, 11), (40, 9), (100, 6), (200, 3)]:
            parts = m.partition(points, cm / 100)
            witness = m.packing(points, cm / 100)
            self.assertEqual(len(parts), n)
            self.assertEqual(len(set(witness)), n)
            self.assertEqual(sorted(i for g in parts for i in g), list(range(16)))

            # Check both witnesses using integer micrometres.
            def squared(i, j):
                return sum(
                    (round(x * 10**6) - round(y * 10**6)) ** 2
                    for x, y in zip(points[i], points[j], strict=True)
                )

            for i, j in combinations(witness, 2):
                self.assertGreater(squared(i, j), (cm * 10000) ** 2)
            for g in parts:
                for i, j in combinations(g, 2):
                    self.assertLessEqual(squared(i, j), (cm * 10000) ** 2)
