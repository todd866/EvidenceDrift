import unittest
from itertools import product
from partnergain import pair_options, extend


class Returns(unittest.TestCase):
    def test_pairing(self):
        chosen = [('A', 1, 3), ('B', 4, 6)]
        other = [('B', 2, 1), ('A', 4, 7)]
        self.assertEqual(list(pair_options(chosen,other)), [(1,1,1,1,3)])
        self.assertEqual(set(pair_options(chosen,other,False)), {(1,1,1,1,3),(0,1,1,1,9)})

    def test_pooling(self):
        options = {(0,1,1,0,4),(1,0,0,1,2),(0,0,0,0,0)}
        states = {(0,)*5}
        for _ in range(4):
            states = extend(states, options)
        self.assertEqual(states, {tuple(map(sum,zip(*p))) for p in product(options,repeat=4)})

    def test_receipts(self):
        for a,b,c,d in product(range(4), repeat=4):
            for x,y in [(b,d),(d,b)]:
                coin = sum(2*i+2*j for i,j in product((a,x),(c,y)))/4
                self.assertEqual(2*(a+c)-coin,a+c-b-d)
