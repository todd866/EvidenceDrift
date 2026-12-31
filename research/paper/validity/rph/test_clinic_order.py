from unittest import TestCase
from clinic_order import parse,stats,fits,order,top


class Clinic(TestCase):
    def test_masked(self):
        for s in ('"*/*"','0/15','N/A','','0'):
            self.assertIsNone(parse(s))
        self.assertEqual(parse('50.8'),508)
        self.assertTrue(fits(250,500,5))
        self.assertFalse(fits(250,500,6))

    def test_reversals(self):
        a,b=(400,500,8),(450,450,10)
        rows={'a':a,'b':b,'c':(400,450,9)}
        self.assertEqual(stats(rows,rows,50)[1:3],[1,1])
        self.assertEqual(stats(rows,rows,50)[8:],[1,1,1])
        self.assertEqual(stats(rows,{'b':a,'a':b},50)[8:],[1,1,0])
        self.assertEqual(order(a,b,51),0)
        self.assertEqual(top(rows,1),{'a'})
        self.assertFalse(top({'x':a,'y':a},1))

    def test_block_shuffle(self):
        from itertools import permutations,product
        from fractions import Fraction
        from clinic_shuffle import expected
        ids=[('A',1),('A',2),('A',3),('B',4),('B',5)]
        old=dict(zip(ids,[(*v,None) for v in [(100,400),(250,300),(300,200),(150,250),(350,100)]]))
        new=dict(zip(ids,reversed(list(old.values()))))
        scores=[]
        for a,b in product(permutations(ids[:3]),permutations(ids[3:])):
            shuffled=dict(zip(ids,(new[k] for k in a+b)))
            scores.append(stats(shuffled,old,1)[-1])
        self.assertEqual(expected(old,new,1)[-1],Fraction(sum(scores),len(scores)))
