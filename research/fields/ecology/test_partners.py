from itertools import product, permutations
from unittest import TestCase
from partners import capacity, carry, links, pairings, shifts


class Options(TestCase):
    def test_graphs(self):
        edges = list(product(range(3),range(3,6)))
        for mask in range(512):
            graph = {e for i,e in enumerate(edges) if mask & (1<<i)}
            best = max(sum(e in graph for e in zip(range(3),p))
                       for p in permutations(range(3,6)))
            self.assertEqual(capacity(graph),best)
        self.assertEqual(len(set(pairings(tuple(range(12))))),10395)

    def test_carry(self):
        for row in product((-1,0,1),repeat=6):
            for age in range(4):
                graph = {(i,j) for i,a in enumerate(row) for j,b in enumerate(row)
                         if a<0<b and 0<i-j<=age}
                self.assertEqual(carry(row,age),capacity(graph))
        self.assertEqual(carry([3,5,-4,-4],2),8)

    def test_independent(self):
        r = [[i]*12 for i in range(5)]
        records = [(r,r)]*3
        actual,num,den,_ = shifts(records)
        self.assertEqual(actual,0)
        expected = 60*sum(capacity(links([(x,x) for x in row],0)[1])
                          for row in product(range(-2,3),repeat=3))
        self.assertEqual((num,den),(expected,125))
