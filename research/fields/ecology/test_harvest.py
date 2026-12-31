from unittest import TestCase
from itertools import product
from harvest import overlap,anomalies,joint,reassign
from statistics import mean


class Harvest(TestCase):
    def test_bounds(self):
        for n in range(6):
            sets = [{i for i in range(n) if m&(1<<i)} for m in range(2**n)]
            for a,b in product(range(n+1),repeat=2):
                counts = [len(x&y) for x in sets if len(x)==a for y in sets if len(y)==b]
                self.assertEqual(overlap(a,b,n),(min(counts),max(counts)))

    def test_timing(self):
        a = [[j+i for i in range(12)]+[500] for j in range(5)]
        b = a[::-1]
        self.assertEqual(sum(anomalies(a)),0)
        self.assertEqual(joint(a,b)[:2],(24,24))
        counts = list(reassign([(a,b)]))
        self.assertEqual(len(counts),120)
        self.assertEqual(mean(counts),joint(a,b)[2]/5)
        self.assertEqual(min(counts),0)
