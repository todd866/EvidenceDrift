from itertools import combinations
from math import comb
import unittest
from caveuse import miss, frames, pool


class CaveTest(unittest.TestCase):
    def test_draw(self):
        for n in range(9):
            for m in range(n+1):
                for k in range(n+1):
                    good = sum(all(i >= k for i in draw)
                               for draw in combinations(range(n), m))
                    self.assertEqual(miss(n,k,m), good/comb(n,m))

    def test_cutoff(self):
        self.assertGreater(miss(6085,13,1251), .05)
        self.assertLessEqual(miss(6085,13,1252), .05)
        self.assertAlmostEqual(miss(6085,13,304), .5133, places=4)

    def test_frames(self):
        rows = {"8": (0,0,0,0,3,28,80,15,244),
                "9": (0,0,0,0,0,6,7,0,60)}
        self.assertEqual(list(frames(pool(rows, "8 9")).values()), [304,202,34,3])
        with self.assertRaises(ValueError):
            miss(2, 1, 3)
