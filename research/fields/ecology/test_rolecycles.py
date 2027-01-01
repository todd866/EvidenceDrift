from itertools import combinations, product
from unittest import TestCase
from collections import Counter
from random import Random
from rolecycles import flexible, balanced, swap, census, split, outcomes


class Roles(TestCase):
    def test_cycles(self):
        for choices in product((-1,0,1), repeat=6):
            edges = {(a,b) if c==1 else (b,a) for (a,b),c in
                     zip(combinations(range(4),2),choices) if c}
            self.assertEqual(flexible(edges),set().union(*balanced(edges)))

    def test_mutual(self):
        arcs = {(1,2):{1,2},(2,1):{1,3},(2,3):{2},(3,1):{2},(3,2):{4}}
        f,s = split(arcs)
        self.assertEqual(outcomes(s,set().union(*f.values())),(1,1))
        self.assertEqual(census(f,s),[(0,1),(1,1)])

    def test_swaps(self):
        def degree(e):
            return Counter(x for x,y in e),Counter(y for x,y in e)
        e = {(a,(a+1)%10) for a in range(10)}
        start = degree(e)
        fixed = {(0,5),(5,0)}
        for seed in range(10):
            self.assertGreater(swap(e,fixed,Random(seed),500),0)
            self.assertEqual(degree(e),start)
            self.assertFalse(e & fixed)
            self.assertTrue(all((b,a) not in e for a,b in e))
