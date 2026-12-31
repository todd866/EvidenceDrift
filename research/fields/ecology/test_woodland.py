from woodland import dp, extract, stats, Path, F
import unittest, os
from math import comb, prod
from itertools import combinations
from collections import Counter


class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = extract(Path(os.environ["WOODLAND_PDF"]))

    def test_transcription(self):
        for k, target in enumerate(
            [(15424, 263, 8), (3854, 136, 6), (3782, 347, 11), (3809, 282, 8)]
        ):
            q = [r for r in self.rows if r[0] == k]
            self.assertEqual(
                (sum(r[2] for r in q), sum(r[3] for r in q), sum(r[1] == 1 for r in q)),
                target,
            )

    def test_equal(self):
        for n in (6, 12, 18):
            avg, majority, all4, missing, both = stats(self.rows, n, lambda r: 1)
            self.assertEqual(avg, F(n * 14, 49))
            self.assertEqual(
                majority,
                F(
                    sum(
                        comb(14, i) * comb(35, n - i) for i in range(n // 2 + 1, n + 1)
                    ),
                    comb(49, n),
                ),
            )
            self.assertEqual(missing, F(comb(25, n), comb(49, n)))
            self.assertLessEqual(both, min(majority, all4))

    def test_four(self):
        d = dp(self.rows, 12, lambda r: 1)
        self.assertEqual(
            sum(v for (m, h), v in d.items() if m == 15 and h > 6),
            sum(
                (comb(14, k) - comb(8, k) - comb(6, k))
                * (comb(35, 12 - k) - comb(24, 12 - k) - comb(11, 12 - k))
                for k in range(7, 11)
            ),
        )

    def test_weighted(self):
        q = self.rows[::5]
        for w in (lambda r: r[2], lambda r: r[3], lambda r: F(1, r[2])):
            brute = Counter()
            for sub in combinations(q, 5):
                brute[
                    sum(1 << i for i in set(r[0] for r in sub)),
                    sum(r[0] < 2 for r in sub),
                ] += prod(map(w, sub))
            self.assertEqual(dp(q, 5, w), brute)
            self.assertEqual(dp(q[::-1], 5, w), brute)
