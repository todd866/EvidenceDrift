import unittest
from itertools import combinations, product
from collections import Counter
from households import L, S, hist, joint, grouped, independent, fingerprint, contrast


class Check(unittest.TestCase):
    def test_hist(self):
        for families in ((1, 2, 3), (4, 1), (5, 2)):
            pop = [i for i, n in enumerate(families) for _ in range(n)]
            for k, t in enumerate(hist(families)):
                ref = Counter()
                for subset in combinations(pop, k):
                    h = Counter(Counter(subset).values())
                    ref[tuple(h[j] for j in range(1, 6))] += 1
                self.assertEqual(t, ref)

    def test_joint(self):
        for a, b in zip(hist(L), hist(S)):
            keys = a.keys() | b.keys()
            brute = sum(
                max(a[i] * b[j], b[i] * a[j]) for i, j in product(keys, repeat=2)
            )
            self.assertAlmostEqual(joint(a, b), brute / (2 * a.total() ** 2))

    def test_recovery(self):
        for k in range(1, 7):
            for f in (L, S):
                t = grouped(f, 6, k)
                self.assertEqual(t.total(), 6 ** len(f) * k ** sum(f))
                self.assertEqual(
                    sum(
                        sum(i * j for i, j in enumerate(h, 1)) * w for h, w in t.items()
                    ),
                    4 * t.total(),
                )
                if k == 6:
                    self.assertEqual(contrast(t, independent(f, 6)), 0.5)

    def test_moments(self):
        self.assertEqual(fingerprint(L, 3), fingerprint(S, 3))
        self.assertNotEqual(fingerprint(L, 4), fingerprint(S, 4))
