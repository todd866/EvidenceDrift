import os
import unittest
from pathlib import Path
import numpy as np
from nilemask import COUNTS,OCC,FOLD,read,baseline,bars


class Panels(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(COUNTS.sum(),41141)
        self.assertEqual(OCC.sum(),105693)
        for w,expected in [(COUNTS,False),(OCC,True)]:
            feasible=2*abs(FOLD@w-100*w.sum())<=w.sum()
            self.assertTrue((feasible==expected).all())

    def test_independent_bar(self):
        fig,_=read(Path(os.environ['NILE_DIR']))
        np.testing.assert_allclose(baseline(fig),OCC/OCC.sum(),atol=.0015)

    def test_s6(self):
        _,s=read(Path(os.environ['NILE_DIR']))
        for shift in [-2,0,2]:
            b=bars(s,shift)
            self.assertLess(abs(b.sum(axis=1)-1).max(),.015)
            self.assertTrue((b[:,0,0,:]<b[:,0,1,:]).all())
            self.assertTrue((b[0,3,0,:]<b[0,3,1,:]).all())
