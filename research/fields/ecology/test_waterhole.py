import unittest
from itertools import combinations
from waterhole import available,describe


class Waterhole(unittest.TestCase):
    def test_schedule(self):
        for delay in (0,1,3,5):
            counts = [available(v,delay) for v in combinations(range(24),4)]
            self.assertEqual(min(counts),24-4*(1+delay))
            self.assertEqual(max(counts),20-delay)

    def test_wrap(self):
        self.assertEqual(available([23,0,1],2),19)
        self.assertEqual(available([],2),24)

    def test_discordance(self):
        rows = [(None,1,1,d,r) for d,r in [(1,.5),(-1,.5),(1,2),(0,1)]]
        self.assertEqual(describe(rows),(4,2,2,1,.75))
