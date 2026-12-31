from itertools import combinations, combinations_with_replacement
from unittest import TestCase

from ankle import audit, histograms, permutation


class Ankle(TestCase):
    def test_small_complete(self):
        for k in range(1, 5):
            cases = {}
            for v in combinations_with_replacement(range(1, 9), k):
                if sum(v) > 8:
                    continue
                sd = round(100*((sum(i*i for i in v)-sum(v)**2/6)/5)**.5)
                cases.setdefault((sum(v), sd), set()).add(v[::-1])
            for (total, sd), expected in cases.items():
                self.assertCountEqual(histograms(6, total, k, sd), expected)

    def test_patient_permutation(self):
        v = (3, 2, 1, 1, 0, 0, 0)
        tails = [abs(sum(w)*7-3*7) >= abs(5*7-3*7) for w in combinations(v, 3)]
        self.assertEqual(permutation((1, 1), (3, 2), 4, 3), sum(tails)/len(tails))

    def test_replay(self):
        for g, sizes, crosses in [
            ([(263,64,46,61), (40,22,11,111)], (8,2), True),
            ([(263,20,15,33), (40,13,8,69)], (1,1), False),
            ([(263,14,12,26), (40,7,4,59)], (1,1), True),
        ]:
            counts, (pooled, welch, perm, _, _), binary = audit(g)
            self.assertEqual(counts, sizes)
            self.assertLess(max(pooled[1], perm[1]), .05)
            self.assertEqual(welch[0] > .05, crosses)
            self.assertEqual(binary > .05, crosses)
