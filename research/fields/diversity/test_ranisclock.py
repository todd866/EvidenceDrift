import os
from pathlib import Path
import unittest
from math import exp
import numpy as np
from scipy.integrate import quad
from ranisclock import fits, model, required, routes, read, END, arc


class Clock(unittest.TestCase):
    def test_direction(self):
        for t in (15, 50, 80):
            x = t/40
            self.assertAlmostEqual(model(80,2).cdf(t), 1-exp(-x)*(1+x))

    def test_quantiles(self):
        rows = fits(Path(os.environ['HUB_DIR'])/'rs1.pdf')
        self.assertEqual([(t,k) for name,_,t,_,_,k,*_ in rows if '&' in name],
                         [(79,2.4),(81,2.9)])
        for _,_,t,_,_,k,*_ in rows:
            d = model(t,k)
            for wait in (0,10):
                for late in (.05,.1):
                    speed = required(4548,d,late,wait)
                    upper = wait + 4548/speed
                    self.assertAlmostEqual(quad(d.pdf,0,upper)[0],late)
            self.assertTrue(np.isinf(required(4548,d,.1,100)))

    def test_routes(self):
        grid = read(Path(os.environ['HUB_DIR']))[2]
        for name,cell,snap,air,grid_km in routes(grid,-70):
            self.assertLess(snap,40)
            self.assertGreater(grid_km,air)
            self.assertLess(grid_km,1.2*air)
            if name == 'Gulf':
                self.assertAlmostEqual(grid_km,4548,places=0)
        self.assertAlmostEqual(arc(END,END)[0,0],0)
