from itertools import permutations, product
import unittest
from councils import edits, fit, profile


class Check(unittest.TestCase):
    def test_prefix(self):
        for p in map("".join, product("01?", repeat=4)):
            for o in permutations(range(4)):
                expected = min(
                    sum(p[j] != "?" and int(p[j]) != (i < k) for i, j in enumerate(o))
                    for k in range(5)
                )
                self.assertEqual(edits(p, o), expected)

    def test_completion(self):
        # Directly enumerate completions and subsets. Kept sets must be nested.
        rows = ["01?", "101", "?10", "111", "010", "010", "0?1"]
        best = 0
        for bits in product("01", repeat=3):
            fill = iter(bits)
            sets = [
                {j for j, c in enumerate(p) if (next(fill) if c == "?" else c) == "1"}
                for p in rows
            ]
            for keep in product([0, 1], repeat=len(rows)):
                s = [a for a, k in zip(sets, keep) if k]
                if all(a <= b or b <= a for a in s for b in s):
                    best = max(best, len(s))
        self.assertEqual(min(fit(rows))[0], len(rows) - best)

    def test_mediation(self):
        r = dict(enumerate([1, 2, None, 2, 3, 2], 338))
        self.assertEqual(profile(r), "01?010")
        self.assertEqual(profile(r, True), "01?011")
