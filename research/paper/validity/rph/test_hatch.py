import unittest
from math import exp,sqrt
from random import Random
from fractions import Fraction as F
from importlib.util import find_spec
from hatch import bound,mh,weights,ALL,BOTH


class Hatch(unittest.TestCase):
    def test_rounding(self):
        for drift,low,high in ((0,1256,1404),(1,1248,1424)):
            a,b,w=bound(drift=drift)
            self.assertGreater(a,F(low,1000))
            self.assertLess(b,F(high,1000))
            self.assertGreater(w,121)
            # lower Wald limit exceeds 1 iff log(a) > z / sqrt(w).
            from hatch import logs
            self.assertGreater(logs(a)[0]**2*w,F('1.96')**2)

    @unittest.skipUnless(find_spec("statsmodels"),"optional reference implementation")
    def test_nested(self):
        from statsmodels.stats.contingency_tables import StratifiedTable
        import numpy as np
        rng=Random(307)
        count=0
        for i in range(100):
            rows=[(rng.randrange(24,42),rng.randrange(44,66),
                   rng.randrange(18,34),rng.randrange(50,70)) for _ in range(30)]
            def summary(block):
                r,v=mh(block)
                ref=StratifiedTable(np.array(block).reshape(-1,2,2).transpose(1,2,0))
                self.assertAlmostEqual(r,ref.oddsratio_pooled)
                self.assertAlmostEqual(v,ref.logodds_pooled_se**2)
                return tuple(round(100*r*exp(j*sqrt(v))) for j in (0,-1.96,1.96))
            total,part=summary(rows),summary(rows[:10])
            if min(total[0],part[0])<=101:
                continue
            l,h,_=bound(total,part)
            target=mh(rows[10:])[0]
            self.assertLessEqual(l,target)
            self.assertGreaterEqual(h,target)
            count+=1
        self.assertGreater(count,90)

    def test_degenerate(self):
        with self.assertRaises(ValueError):
            bound(ALL,ALL)
        with self.assertRaises(ValueError):
            weights((100,80,125))
