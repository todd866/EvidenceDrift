import os
import unittest
from nilesplit import *
from scipy.integrate import solve_ivp


class Clock(unittest.TestCase):
    def test_digits(self):
        for cutoff in [185,205,225]:
            values=read(Path(os.environ['NILE_DIR']),cutoff)
            np.testing.assert_allclose([v[1] for v in values.values()],
                                       [75,32,63,21,56,16,37,61,21],atol=.4)

    def test_clock_witnesses(self):
        obs={p:np.rint(v) for p,v in read(Path(os.environ['NILE_DIR'])).items()}
        for r,ew in [(None,27),(9.5,30),(34,55)]:
            witness=clock(obs,r,(ew,ew))
            self.assertIsNotNone(witness)
            for i in range(5):
                self.assertTrue((witness<=np.maximum(witness[:,i,None],witness[i,None,:])).all())
            for key,(a,b,c) in obs.items():
                i,j=map(NAMES.index,key)
                if r is not None:
                    a,c=b-r,b+r
                self.assertTrue(a<=witness[i,j]<=c)
        self.assertIsNone(clock(obs,None,(28,28)))
        self.assertIsNone(clock(obs,9.49))
        self.assertIsNone(clock(obs,33.99,(55,55)))

    def test_rate(self):
        # Integrate conditional probability of same deme directly.
        for m in [.0003,.0015]:
            p=[1.,0.]
            for start,end,mig in [(10,25,m),(25,55,0)]:
                p=solve_ivp(lambda t,y:2*mig*(1-2*y)-y*(1-y)/20000,
                            (0,(end-start)*1000/30),p,rtol=1e-10,atol=1e-12).y[:,-1]
                self.assertAlmostEqual(p[1]/p[0],rate(end,90,m),places=8)
        self.assertEqual(thresholds(90,0),[90]*3)
        self.assertEqual(thresholds(30,.0015),thresholds(90,.0015))
