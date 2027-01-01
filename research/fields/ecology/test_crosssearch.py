import unittest
from itertools import combinations
import numpy as np
from crosssearch import BASE,menu,process,chance,solve,rounds


class Shared(unittest.TestCase):
    def test_normalization(self):
        for mode in ('sequential','reject','pair','independent'):
            w=menu(BASE*2,2,3)
            total=sum(chance(w,triple,mode) for triple in combinations(w,3))
            if mode in ('sequential','reject'):
                self.assertAlmostEqual(total,1.)
            else:
                self.assertTrue(0<total<1)

    def test_absorption(self):
        for mode in ('sequential','reject','pair','independent'):
            p=process(BASE*2,mode)
            self.assertTrue((p>=0).all())
            np.testing.assert_allclose(p.sum(axis=1),1)
            t=solve(BASE*2,mode)
            total,early=rounds(p,1)
            self.assertAlmostEqual(total,sum(t),places=6)
            self.assertAlmostEqual(early,t[0],places=6)
            self.assertAlmostEqual(t[-1],1/p[15,16])
            epochs,_=rounds(p,37)
            self.assertTrue(total/37<=epochs<total/37+1)

    def test_constant_waste(self):
        w=menu(BASE*2,3,0)
        for f in (0,.01,.1,1):
            base=sum(chance(w,t,"independent") for t in combinations(w,3))
            modified=sum(chance(w,t,"same-risk",f) for t in combinations(w,3))
            self.assertAlmostEqual(base,modified)

    def test_uniform(self):
        # Six discoveries, then two possible finishing triples.
        self.assertAlmostEqual(sum(solve(BASE*2,explore=1)),480.5)
        self.assertAlmostEqual(solve(BASE*2,explore=1)[-1],110)
