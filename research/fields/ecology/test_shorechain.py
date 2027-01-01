from itertools import product
from math import prod
import unittest
import numpy as np
from shorechain import paths,three,update,districts


class History(unittest.TestCase):
    def test_exact_enumeration(self):
        q=np.array([[.4,.7,.2],[.7,.3,.5],[1.,.2,.7],[.3,.5,.9]])
        f=.37
        for rule in [0,.25,1,'step']:
            expected=np.zeros(3)
            for loc in product(range(3),repeat=4):
                prob=prod(q[i,x] for i,x in enumerate(loc))/3
                for a,b in zip(loc,loc[1:]):
                    if rule=='step':
                        prob*=.5*(int(max(0,a-1)==b)+int(min(2,a+1)==b))
                    else:
                        prob*=rule/3+(1-rule)*(a==b)
                for hits in product([0,1],repeat=4):
                    mass=prob*f**sum(hits)*(1-f)**(4-sum(hits))
                    n=len({x for x,h in zip(loc,hits) if h})
                    expected+=mass*np.array([1,n,n>=3])
            np.testing.assert_allclose([*paths(q,rule,f),three(q,rule,f)],expected,atol=1e-12)

    def test_uniform(self):
        for r in [0,.25,1,'step']:
            np.testing.assert_allclose(update(np.ones((1,24))/24,r),1/24)

    def test_no_land_or_no_loss(self):
        a=np.array([[1.,0,0,0],[1.,1,1,1]])
        q,total=districts(a,a*0,2)
        self.assertEqual((total,q.shape),(2,(2,1)))
        self.assertEqual(paths(q,0)[0],0)
