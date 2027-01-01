import unittest
from pathlib import Path
import numpy as np
from tpltrunk import frontier


class Major(unittest.TestCase):
    def test_rival(self):
        # A purely tributary path is a cheaper alternative than walking.
        idx, price = frontier(100, np.array([10, 20]), np.array([80, 60]), np.array([0, 60]), .5)
        self.assertEqual(idx, 1)
        self.assertEqual(price, .5)

    def test_grid(self):
        groups = Path('tpltrunk.txt').read_text().split('fine 0/-31/-65 ')[1:]
        self.assertEqual(len(groups), 4)
        for group in groups:
            sets = group.splitlines()[0].split(' coarse ')
            a, b = [np.fromstring(s.strip('[] '), sep=' ') for s in sets]
            self.assertEqual(len(a), 3)
            self.assertLess(max(abs(a-b)), 2)
            for row in group.splitlines()[2:14]:
                age, h, mid, lo, hi = map(float, row.split())
                self.assertTrue(lo <= mid <= hi)
