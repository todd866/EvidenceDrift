import unittest
import numpy as np
from pooling import load, scenarios, pool, leave_one, detection


class TestPooling(unittest.TestCase):
    def setUp(self):
        self.s = scenarios(load())

    def test_reproduce(self):
        for key,values in {
            "year": [.86,.76,.97,.0330],
            "integrated":[.87,.75,1.01,.0219],
            "ward":[.95,.68,1.32,.0130],
            "consult":[.65,.31,1.38,.0463],
            "delirium":[.81,.71,.92,.0266],
            "readmit":[.50,.23,1.12,.5352]
        }.items():
            rr,l,h,tau,*_ = pool(self.s[key])
            self.assertEqual([round(rr,2),round(l,2),round(h,2),round(tau,4)],values)
        for key,q in zip(("year","integrated","consult","ward","delirium"),
                         (.00274,.01413,.26983,.39659,.19023)):
            self.assertAlmostEqual(pool(self.s[key])[5],q,places=5)

    def test_counts(self):
        self.assertEqual(pool(self.s["all"])[6:],(2220,2000))
        self.assertEqual(pool(self.s["delirium"])[6:],(2052,1846))
        self.assertEqual(pool(self.s["once"])[6:],(8294,11335))
        self.assertEqual(len({r[2] for r in self.s["once"]}),13)
        self.assertFalse(any(16<=int(r[2])<=25 for r in self.s["year"]))
        self.assertEqual(len(self.s["randomised"]),4)
        self.assertEqual(len(self.s["historical"]),7)
        self.assertEqual(len(self.s["other"]),6)

    def test_sensitivity(self):
        np.testing.assert_allclose(pool(self.s["once"])[:3],[.86486,.76316,.98010],atol=.00001)
        self.assertEqual([k for k,v in leave_one(self.s["all"]).items() if v[2]<1],["Kusen"])
        self.assertEqual([k for k,v in leave_one(self.s["once"]).items() if v[2]>=1],["Folbert16"])
        self.assertEqual(next(i for i in range(3,154) if detection(self.s["all"],i)[2]<1),10)
        self.assertGreater(pool(self.s["randomised"])[2],1)
        self.assertGreater(pool(self.s["readmit"])[2],1)
        self.assertLess(leave_one(self.s["readmit"])["Folbert12"][2],1)
        with self.assertRaises(ValueError):
            detection(self.s["year"],10)
        with self.assertRaises(ValueError):
            pool([["x","x","x",0,7,3,8]]*2)
