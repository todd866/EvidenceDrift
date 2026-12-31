from fractions import Fraction
from itertools import combinations
import os
from pathlib import Path
import unittest
from lapita import miss, overlap, stone


class Checks(unittest.TestCase):
    def test_labels(self):
        folder = Path(os.environ["LAPITA"])
        self.assertEqual(overlap(folder),(4,2,2,0))
        self.assertEqual(stone(folder/"t.pdf"),((13,2),(12,1)))

    def test_biased_draw(self):
        for m in (4,8):
            for odds in (Fraction(1,4),1,4):
                hits = [sum(i<4 for i in subset)
                           for subset in combinations(range(17),m)]
                self.assertEqual(miss(17,4,m,odds),Fraction(hits.count(0),sum(odds**j for j in hits)))
        self.assertEqual(miss(17,4,4),Fraction(143,476))
        self.assertEqual(miss(17,4,8),Fraction(9,170))

    def test_parent_threshold(self):
        self.assertFalse(any(max(parts)<=8 for parts in self.allocations()))
        self.assertTrue(any(max(parts)==9 for parts in self.allocations()))

    @staticmethod
    def allocations():
        return ((a,b,25-a-b) for a in range(26) for b in range(26-a))
