import os
import unittest
from itertools import product
from pathlib import Path
import numpy as np
from mandebflow import geometry, trips, schedule, duration, RULES, INF, PERIOD


class Flow(unittest.TestCase):
    def test_exhaustive(self):
        times=np.array([[2,1,INF,2,2],[3,INF,1,1,2],[2,1,2,3,INF]])
        ground=[1,2]
        for cap in range(5):
            best=[]
            for start in range(5):
                finish=INF
                for a,b in product(range(cap+1),repeat=2):
                    t=start
                    for row,delay in zip(times,[1+a,2+b,0]):
                        t+=int(row[t%5])+delay
                    finish=min(finish,t-start)
                best.append(finish)
            np.testing.assert_array_equal(schedule(times,ground,cap),best)

    def test_still(self):
        bins=duration((3.58,1.),0,.5,300,3,0)
        self.assertTrue((bins==np.ceil(3.58/1.8*300/PERIOD)).all())

    def test_reversal(self):
        a=duration((2.3,.7),.6,.5,300,3,0)
        b=duration((2.3,.7+np.pi),.6,.5,300,3,0)
        np.testing.assert_array_equal(a,np.roll(b,150))

    def test_return(self):
        g=geometry(Path(os.environ['HUB_DIR']),RULES[1])
        times,land=trips(g)
        self.assertLess(schedule(times[:6],land[:5],48).min(),INF)
        self.assertLess(schedule(times[6:],land[6:],48).min(),INF)
        self.assertEqual(schedule(times,land,48).min(),INF)
        self.assertLess(schedule(times,land,96).min(),INF)
