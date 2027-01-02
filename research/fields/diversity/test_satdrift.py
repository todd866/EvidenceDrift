from pathlib import Path
import os
import unittest
import numpy as np
from satdrift import LABELS, data, digitize, floor_z


class Drift(unittest.TestCase):
    def setUp(self):
        self.root=Path(os.environ['SAT_DATA'])
        self.p,self.origin,self.scale=digitize(self.root/'sat1.pdf')

    def test_graph(self):
        self.assertEqual(len(self.p),31)
        self.assertTrue(np.all(np.diff(self.p[:,0])<=0))
        self.assertEqual((self.origin,self.scale),(57,3012.5))
        for black,color in [(85,70),(115,90)]:
            p,_,_=digitize(self.root/'sat1.pdf',black,color)
            self.assertLessEqual(abs(p-self.p).max(),1)

    def test_pairs(self):
        for row,k,_,s,z,_ in data(self.root):
            pos=np.array([(float(s*z)-.2)*self.scale+self.origin,float(s)*self.scale])
            dif=abs(self.p-pos).max(axis=1)
            self.assertEqual([LABELS[i] for i in np.flatnonzero(dif<1)],[k] if row>=27 else [])
            if row>=27:
                self.assertLess(dif.min(),.5)

    def test_extreme(self):
        v=self.p[:,1]
        g=abs(self.p[1,0]-self.p[:,0])
        for r in np.linspace(-1,.99,50):
            ratio=g/np.sqrt(v[1]**2+v**2-2*r*v[1]*v)
            self.assertTrue(np.all(ratio+1e-10>=floor_z(self.p,eps=0)))
        self.assertEqual(sum(floor_z(self.p,eps=2)>1.96),5)
