import os
from pathlib import Path
import unittest
import numpy as np
from gulfmargin import ocean,inputs,compare,sphere,coast,at
from oahub import arc


class Gulf(unittest.TestCase):
    def test_isolated_basin(self):
        z=np.array([[-8,2,2],[2,-10,2],[2,2,-9]])
        self.assertEqual(ocean(z,-8,(0,0)).sum(),1)
        self.assertEqual(ocean(z,-8,(0,0),True).sum(),3)
        self.assertEqual(ocean(z,2,(0,0)).sum(),9)

    def test_aggregate(self):
        rows=np.array([[.4,.42,.90,.35],[.2,.25,.3,.45]])
        gaps=compare(rows,np.array([30,200,0,500]),np.array([True,True,False,True]))
        np.testing.assert_allclose(gaps,[.02,.25])

    def test_distances(self):
        p=np.array([[28.75,52.75],[26.25,55.25]])
        z,h=inputs(Path(os.environ['HUB_DIR']))
        a,_=coast(z,-85,p)
        b,_=coast(z,-65,p)
        self.assertTrue(np.all(a>=b))
        self.assertAlmostEqual(z[at(p,240)][0],2328.1567,places=3)
        self.assertAlmostEqual(12742*np.arcsin(np.linalg.norm(np.diff(sphere(p),axis=0))/2),
                               arc(p,p)[0,1])
        self.assertTrue(all(lo<=mid<=hi for lo,mid,hi,_ in h.values()))
