import os
import unittest
from pathlib import Path
import numpy as np
import tihama as t


class Tihama(unittest.TestCase):
    def test_isolated_basin(self):
        z=np.eye(3,dtype=bool)
        self.assertEqual(t.component(z,(0,0)).sum(),1)
        self.assertEqual(t.component(z,(0,0),True).sum(),3)

    def test_land_sea(self):
        z,l=t.inputs(Path(os.environ['HUB_DIR']))
        d,a=t.geometry(z)
        now=t.sea(z,0)
        wet=t.sea(z,l[55][1])
        self.assertFalse((wet & ~now).any())
        self.assertTrue(360<z[t.cell(*t.SITE)]<370)
        self.assertLess(d[t.cell(*t.SITE)],.34)
        self.assertTrue(99<d[wet].min()<101)
        self.assertGreater(d[[0,-1],:].min(),180)
        t1,g,b=t.strip(z,wet,now,d,a,10,160)
        self.assertFalse((b & wet).any())
        self.assertTrue(.95<g<.96)
        self.assertGreater(t1,3200)
        self.assertFalse(b[:,[0,-1]].any())
        self.assertAlmostEqual((b*~now*a).sum(),147,delta=.1)
        mainland=t.component(~now,t.cell(*t.SITE),True)
        for level in l[55]:
            _,_,band=t.strip(z,t.sea(z,level),now,d,a,10,160)
            self.assertFalse((mainland & band).any())
