import os, unittest
from pathlib import Path
from statistics import correlation
import numpy as np
from neandsites import load, reversal, corr


class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load(Path(os.environ["EARLY_FILE"]))

    def test_triangle(self):
        names, (z, f, h), pop, _, _ = self.data
        idx = np.triu_indices(len(z), k=1)
        self.assertAlmostEqual(correlation(z[idx], f[idx]), corr(z, f), places=11)

    def test_reverse(self):
        names, mats, pop, _, early = self.data
        e = [i for i, n in enumerate(names) if pop.get(n) == "EAS"]
        w = [i for i, n in enumerate(names) if pop.get(n) == "WEur"]
        old = [names.index(x) for x in early[:3]]
        late = names.index("BK1653")
        keep = np.logical_and.reduce([reversal(m, old, late, e, w) for m in mats])
        for a, i in enumerate(e):
            for b, j in enumerate(w):
                expected = all(
                    m[late, i] < m[late, j] and all(m[k, i] > m[k, j] for k in old)
                    for m in mats
                )
                self.assertEqual(expected, keep[a, b])
        self.assertEqual(keep.sum(), 1042)

    def test_worst_case(self):
        for i in range(21):
            for j in range(21 - i):
                left = (37 - i) * (36 - j)
                self.assertGreater(left - 290, left / 2)
