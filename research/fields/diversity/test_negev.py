import itertools
import unittest
from negev import compare, np

class Bounds(unittest.TestCase):
    def test_permutations(self):
        # Exhaust couplings of four equally weighted observations, including ties.
        for a,b in [([1,1,2,4],[0,2,3,3]),([0,2,2,4],[0,2,2,4])]:
            for lag in range(7):
                fractions=[sum(x>=y+lag for x,y in zip(a,p))/4
                           for p in itertools.permutations(b)]
                x,y=[np.bincount(v,minlength=5)/4 for v in (a,b)]
                self.assertEqual(compare(x,y,lag),
                                 (np.mean(fractions),min(fractions),max(fractions)))

    def test_ties(self):
        p=np.array([0.,1.])
        self.assertEqual(compare(p,p,1),(0.,0.,0.))
        self.assertEqual(compare(p,p,0),(1.,1.,1.))
