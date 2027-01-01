from unittest import TestCase
from math import comb
from capetransport import DATA, ROWS, LAYERS, changes, pair, odds, reference, F


class Layers(TestCase):
    def test_sums(self):
        for i,k in enumerate(LAYERS):
            for m in (0,1):
                a,b,total = ROWS[k][m+1]
                self.assertEqual((a,b),(DATA['Turbo'][i][m],DATA['Perna'][i][m]))
                self.assertEqual(sum(r[i][m] for r in DATA.values())-total,
                                 (0,2,-1,0)[i] if m else 0)
        self.assertEqual(sum(x for x,y in DATA['Burnupena']),50)
        self.assertEqual(sum(x for x,y in DATA['Perna']),178)

    def test_ratio(self):
        counts,mass = pair((0,),(1,))
        self.assertEqual(counts,(82,10,64,25))
        self.assertEqual(mass,(45380,1111,41900,6680))
        data = changes(0,1,10)
        self.assertEqual(set(data),{'Turbo','Perna','Burnupena'})
        self.assertEqual(odds(mass)/odds(counts),data['Perna'][2]/data['Burnupena'][2])
        for group in ((1,),(1,2),(1,2,3)):
            c,m = pair((0,),group)
            self.assertGreater(odds(m),2*odds(c))

    def test_distribution(self):
        for group in ((1,),(1,2),(1,2,3)):
            counts,mass = pair((0,),group)
            a,b,c,d = counts
            # Allocate the fixed layer total between two species instead.
            for t in (F(1),odds(mass)):
                weights = {x:comb(a+c,x)*comb(b+d,a+b-x)*t**x
                           for x in range(max(0,a-d),min(a+c,a+b)+1)}
                expected = sum(x*w for x,w in weights.items())/sum(weights.values())
                tail = sum(w for w in weights.values() if w<=weights[a])/sum(weights.values())
                self.assertEqual(reference(counts,t),(expected,tail))
