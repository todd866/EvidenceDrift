from itertools import product
import os
import unittest
import numpy as np
from islanddates import read, decomposition, two_pulses, contrasts


class Island(unittest.TestCase):
    def test_source(self):
        data = read(os.environ['DATES_INPUT'])
        rows = [v for g in data.values() for v in g.values()]
        self.assertEqual(len(rows),209)
        self.assertTrue(all(v[2]<.05 for v in rows))
        del data['Keerom'],data['Sorong']
        self.assertEqual(sum(map(len,data.values())),183)
        shared = set.intersection(*map(set,data.values()))
        expected = set(product(['Baining','Keerom','Papuan Highland East','Sorong'],
                               ['Taiwan','Thai']))
        self.assertEqual(shared,expected)
        t = np.array([[g[p][0] for p in sorted(shared)] for g in data.values()])
        self.assertTrue((t*32/27<3500).all())
        np.testing.assert_allclose(decomposition(t),[88.977,.929,10.094],atol=.00051)

    def test_components(self):
        np.testing.assert_allclose(decomposition(np.array([[0,2],[2,4]])),[50,50,0])
        np.testing.assert_allclose(decomposition(np.eye(2)),[0,0,100])

    def test_order(self):
        t = np.array([[0,0],[1,1],[9,9]])
        self.assertEqual(contrasts(t,np.ones_like(t)),(3,2))

    def test_mixture(self):
        t = np.linspace(1025,2975,60)
        for h in [.005,.01,.02]:
            f,next_t = two_pulses(t,h)
            self.assertTrue((np.diff(f)<0).all())
            self.assertTrue(((next_t<t)&(next_t>1000)).all())
            y = [f*np.exp(-h*k*1000/27)+(1-f)*np.exp(-h*k*3000/27) for k in [1,2,3]]
            self.assertTrue((y[0]*y[2]>y[1]**2).all())
