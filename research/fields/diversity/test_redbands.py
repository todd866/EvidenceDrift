import os
from pathlib import Path
import unittest
import numpy as np
from scipy import ndimage as ndi
import redbands as r


class RedBands(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        z,levels=r.relief(Path(os.environ['HUB_DIR']))
        cls.modern=r.coast(z,0)
        cls.ancient=r.coast(z,levels[1])
        cls.a=r.measures(z,levels[1],cls.modern)

    def test_partition(self):
        self.assertEqual(r.cell(15,30)[0],2940)
        self.assertTrue((np.diff(self.a,axis=2)>=0).all())
        self.assertTrue((np.diff(self.a,axis=3)<=0).all())
        for s in range(2):
            lo,hi=[r.fractions(x[:,s,2].sum(axis=0))[0]
                   for x in [self.a[:5],self.a[5:]]]
            self.assertGreater(hi,8*lo)
            self.assertEqual(hi>9*lo,s==0)

    def test_independent_pixel_sum(self):
        # Direct strip summation across a two-degree window straddling
        # the tile join, with a different latitude approximation.
        rows=slice(2940-300,2940+300)
        wet,west,east=self.ancient
        step=r.STEP
        near=ndi.distance_transform_edt(~wet[rows],sampling=(step,step*np.cos(np.deg2rad(15))))
        for s,land in enumerate([west,east]):
            y,x=np.where(land[rows] & (near<=10))
            keep=(y>=60)&(y<540)
            y,x=y[keep],x[keep]
            weights=step**2*np.cos(np.deg2rad(16.25-(y+.5)/240))
            direct=[weights.sum(),weights[~self.modern[0][rows][y,x]].sum()]
            np.testing.assert_allclose(direct,self.a[1:3,s,2,:2].sum(axis=0),rtol=.01,atol=.5)
