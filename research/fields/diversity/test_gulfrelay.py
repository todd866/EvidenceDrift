import unittest
from itertools import combinations_with_replacement
import numpy as np
from gulfrelay import optimum


class Location(unittest.TestCase):
    def test_exact(self):
        rng = np.random.default_rng(413)
        for n in (1, 5, 28, 63):
            for m in (3, 12, 33):
                for bins in (1, 7, n):
                    x = np.maximum(0, rng.random((n,m))-.7)
                    first, (a,b) = optimum(x, rng.integers(bins,size=n))
                    exact = max(np.maximum(x[i],x[j]).sum()
                                for i,j in combinations_with_replacement(range(n),2))
                    self.assertAlmostEqual(exact, np.maximum(x[a],x[b]).sum())
                    self.assertEqual(x[first].sum(), x.sum(axis=1).max())

    def test_non_greedy(self):
        x = np.array([[6,6],[10,0],[0,10]])
        first, pair = optimum(x, np.array([3,5,7]))
        self.assertEqual(first,0)
        self.assertEqual(set(pair),{1,2})
