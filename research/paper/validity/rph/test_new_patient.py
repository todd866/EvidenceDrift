import unittest
from new_patient import discordant,evaluate,uncertainty


class Choices(unittest.TestCase):
    def test_pair(self):
        a,b,c=('WA','2'),('WA','1'),('OR','1')
        g={a:{'Q011':300,'Q019':400},b:{'Q011':200,'Q019':500},c:{'Q011':0,'Q019':550}}
        self.assertEqual(list(discordant(g,50,False)),[(a,b)])
        edges=list(discordant(g,50,True))
        self.assertEqual(len(edges),3)
        self.assertEqual(evaluate(edges,g,'Q019',True,True)[:7],(1,1,1,0,0,1,-10))
        self.assertEqual(evaluate(edges,g,'Q011',False,False)[:7],(3,1,'',1,0,0,10))
        self.assertEqual(evaluate(edges,{},'Q011',True,False)[1],0)

    def test_resampling(self):
        self.assertEqual(uncertainty([[15]]*10),(1.5,)*4)
        self.assertEqual(uncertainty([[15]]*9),('',)*4)
        self.assertEqual(uncertainty([[10]]*9+[[0]*9])[2:],(.471,1.0))

    def test_shared_missing(self):
        from itertools import product
        from patient_bounds import limits
        edges=[(0,1),(0,2),(1,2),(2,3),(3,1)]
        values=[]
        for x,y in product([0,300,1000],repeat=2):
            rates=[100,x,y,500]
            values.append(sum(rates[i]-rates[j] for i,j in edges))
        self.assertEqual(limits(edges,{0:100,3:500}),(min(values),max(values)))
