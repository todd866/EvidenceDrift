import unittest
import numpy as np
from gulflearn import N, SHAPE, X, hits, reachable, advance, evaluate
from gulfphase import phase


class Learn(unittest.TestCase):
    def test_calendar(self):
        count=hits()
        self.assertEqual((count.max(),count.sum()),(1,264))
        ok=count>0
        self.assertEqual(reachable(ok,(0,1)),1)
        self.assertEqual(reachable(ok,(0,2)),6/11)
        nine=phase(X)==9
        self.assertEqual((nine.sum(),ok.ravel()[nine].sum()),(1331,66))

    def test_stationary(self):
        ok=hits()>0
        axes=tuple(range(4))
        for hold in [ok,hits(participants=(0,1))>0]:
            p=np.full(SHAPE,1/N)
            for _ in range(250):
                p=.9*advance(p,hold,axes)+.1/N
            self.assertAlmostEqual(p.sum(),1)
            np.testing.assert_allclose(evaluate(ok,hold,axes,.1)[:2],
                                       [p[ok].sum(),p[~hold].sum()],atol=2e-10,rtol=0)

    def test_participation(self):
        ok=hits()>0
        for axes,positive in [((0,1),False),(tuple(range(4)),True)]:
            p,m,_=evaluate(ok,ok,axes,.02)
            self.assertEqual((p-ok.mean())/4 > .25*m/len(axes),positive)
