import contextlib
import io
import os
from itertools import combinations
from pathlib import Path
import unittest
import numpy as np
from cobraafit import audit,changes


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with contextlib.redirect_stdout(io.StringIO()):
            cls.data = audit(Path(os.environ['COBRAA_DIR']))

    def test_replication(self):
        train,test,aic,_,_,_,_,full,_,_ = self.data
        self.assertTrue(np.all(test>0))
        np.testing.assert_allclose(full[0],train,atol=.2)
        np.testing.assert_allclose(2*train-8,aic,atol=1.01)

    def test_figures(self):
        train,_,_,codes,main,hgdp,fixed,full,removed,theta = self.data
        self.assertEqual([codes[i] for i,d in enumerate(abs(main[0]-train)) if d>.2],['STU'])
        np.testing.assert_allclose(main[1],full[1],atol=.00025)
        self.assertEqual([sum(p[0]>0) for p in (main,hgdp,fixed,removed,theta)],[26,19,18,26,26])
        # Axis uses fractions. Independent main-panel check against dashed line.
        self.assertAlmostEqual(main[1].mean(),(344.183-323.237)*.5/(344.183-297.091),places=4)

    def test_pairs(self):
        a,b = self.data[4][1],self.data[-1][1]
        pairs = [(a[i]-a[j],b[i]-b[j]) for i,j in combinations(range(len(a)),2)]
        kept = [(x,y) for x,y in pairs if min(abs(x),abs(y))>.005]
        self.assertEqual((sum((x<0)!=(y<0) for x,y in kept),len(kept)),(73,223))
        self.assertEqual(changes(a,b,.005),(73,223))
