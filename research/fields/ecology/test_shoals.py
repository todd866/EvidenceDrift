import os
import unittest
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

import shoals as s


class Check(unittest.TestCase):
    def test_allocations(self):
        a = [0, 0, 1, 1, 4, 8]
        for k in range(len(a) + 1):
            self.assertEqual(s.allocations(a, k), Counter(map(sum, combinations(a, k))))

    def test_pairing(self):
        w, e, _p, total = s.survey(Path(os.environ["SHOALS_PDF"]))
        self.assertEqual(w.shape, (38, 3))
        self.assertEqual(list(e[0]), [734206, 369, 14442])
        self.assertEqual(list(e[-1]), [579498, 347987, 1069538])
        self.assertEqual(list(w[32:35, 2]), list(total[32:35, 2]))
        self.assertEqual(list(e[32:35, 2]), [757238, 725171, 1098380])
        coast, inland = s.rain(s.refuge.read(Path(os.environ["REFUGE_DATA"])))

        def indices(a):
            return set(sorted(range(38), key=lambda i: a[i])[:9])

        need = Counter()
        for c, r in zip(coast.T, inland.T):
            need.update(indices(c) & indices(r))
        bad = indices(list(map(sum, e)))
        self.assertEqual([need[i] for i in sorted(need) if i in bad], [14, 12, 4])
        self.assertEqual(
            [need[i] for i in sorted(need) if i not in bad],
            [7, 1, 3, 17, 2, 12, 13, 16, 14],
        )
        self.assertEqual(sum(sum(i in bad for i in indices(r)) for r in inland.T), 56)

    def test_ties(self):
        with self.assertRaises(AssertionError):
            s.low(np.array([1, 1, 2]), 1)
