import unittest
from itertools import combinations_with_replacement
from remission import limits,patterns,score
class Margins(unittest.TestCase):
    def test_all_small_sets(self):
        for n in range(1,5):
            groups={}
            for panel in combinations_with_replacement(patterns,n):
                key=tuple((v.count(1),v.count(0)) for v in zip(*panel))
                groups.setdefault(key,[]).append(tuple(map(sum,zip(*map(score,panel)))))
            for key,v in groups.items():
                self.assertEqual(limits(n,key),tuple((min(x),max(x)) for x in zip(*v)))
