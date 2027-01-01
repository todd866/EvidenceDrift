import unittest
import numpy as np
from itertools import product
from moundcounts import summary

class Places(unittest.TestCase):
    def test_expanded(self):
        names=['a','a','a','b']
        p=[.1,.4,.7,.5]
        rows=[(k,np.array([0,q,1])) for k,q in zip(names,p)]
        total=0.
        for events in product([0,1],repeat=4):
            w=np.prod([q if e else 1-q for e,q in zip(events,p)])
            total+=w*len({n for n,e in zip(names,events) if e})
        np.testing.assert_allclose(summary(rows,0,1),[1.7,1.2,total,1.5])

    def test_cut(self):
        rows=[('a',np.array([0.,1.,1.])),('a',np.array([0.,1.,1.]))]
        np.testing.assert_allclose(summary(rows,0,1),[2,1,1,1])
        np.testing.assert_allclose(summary(rows,1,2),[0,0,0,0])
