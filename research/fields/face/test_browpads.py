import unittest
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from browpads import solve


class Pads(unittest.TestCase):
    def test_exact(self):
        for a,b,y,t in [(.9,1,24,81),(1,.5,38,76)]:
            q,d,mean = solve(np.diag([a,b]),np.array([0.,.5]))
            self.assertAlmostEqual(q[1],y/114)
            self.assertAlmostEqual(d[0],t/114)
            self.assertAlmostEqual(mean,(114*t+57*y)/(2*114**2))

    def test_area(self):
        H = np.array([[2.,.4],[.4,1.]])
        g = np.array([0.,.6])
        ramp = [0.]+[solve(f*H,g)[1][0] for f in np.arange(1,201)/200]
        self.assertAlmostEqual(np.trapezoid(ramp,dx=.005),solve(H,g)[2])

    def test_independent(self):
        rng = np.random.default_rng(42)
        for _ in range(10):
            A = rng.normal(size=(10,10))
            H,g = A@A.T+np.eye(10),rng.random(10)
            q,t,m = solve(H,g)
            ref = minimize(lambda v:v@H@v/2+g@v,np.full(10,.1),
                           constraints={'type':'eq','fun':lambda v:v.sum()-1},
                           bounds=[(0,1)]*10,method='SLSQP',tol=1e-12)
            self.assertTrue(ref.success)
            np.testing.assert_allclose(q,ref.x,atol=2e-6)
            self.assertAlmostEqual(ref.fun,m)

    def test_projection(self):
        lines = Path(__file__).with_name('browpads.txt').read_text().splitlines()
        np.testing.assert_allclose([float(l.split()[-1]) for l in lines if l.startswith('prior')],
                                   [-.12597,-.90190,-.54903,-.56403],atol=.00001)
        self.assertEqual(sum(l.startswith('matched') for l in lines),48)

    def test_outcome_counts(self):
        lines = Path(__file__).with_name('browpads.txt').read_text().splitlines()
        for r,final,mean in [(8,0,14),(0,1,3)]:
            data = np.array([list(map(float,s.split()[1:])) for s in lines
                             if s.startswith(f'matched {r} ')])
            self.assertEqual(len(data),24)
            self.assertTrue((data[:,4:7]==[25,50,25]).all())
            self.assertEqual(sum(a<0<c for a,b,c,d in data[:,-5:-1]),final)
            self.assertEqual(sum(b<0<d for a,b,c,d in data[:,-5:-1]),mean)
            if r==8:
                self.assertTrue((data[:,-3]<0).all())
