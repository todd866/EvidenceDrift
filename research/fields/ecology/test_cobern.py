import os
import unittest
from itertools import permutations
from pathlib import Path

from cobern import describe, matched, read


class Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read(Path(os.environ["COBERN"]))

    def test_denominators(self):
        self.assertEqual(len(self.rows), 31)
        self.assertEqual(sum(r[1] for r in self.rows), 25)
        self.assertEqual(sum(r[2] for r in self.rows), 17)
        self.assertEqual(sum(r[1] and r[3] is not None for r in self.rows), 23)

    def test_variances(self):
        p = [r[0] for r in self.rows if r[1]]
        stats, counts, _ = describe(p)
        n = len(p)
        ss = [sum((x[k] - y[k]) ** 2 for x, y in permutations(p, 2)) for k in range(4)]
        self.assertAlmostEqual(stats[0], ss[0] / (200 * n * (n - 1)))
        self.assertAlmostEqual(stats[5], ss[1] / ss[3])
        self.assertEqual(counts, (218, 0, 300))

    def test_triples(self):
        def inside(r):
            return 70860 <= r[3] <= 71790

        for group in [
            self.rows,
            [r for r in self.rows if r[2]],
            [r for r in self.rows if not r[2]],
        ]:
            n = 0
            tally = [0, 0]
            eligible = [r for r in group if r[1] and r[3] is not None]
            for a, b, c in permutations(eligible, 3):
                if not (inside(a) and inside(b) and not inside(c)):
                    continue
                n += 1
                for j in (0, 1):
                    diff = sum(
                        (a[0][i] - c[0][i]) ** 2 - (a[0][i] - b[0][i]) ** 2
                        for i in [2 * j, 2 * j + 1]
                    )
                    tally[j] += 1 + (diff > 0) - (diff < 0)
            self.assertEqual(matched(group, 4), (n, tally))
