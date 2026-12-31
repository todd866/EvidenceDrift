from unittest import TestCase
import numpy as np
from rule_value import choice, gain, halves, predictions, evaluate, summary


class TestValue(TestCase):
    def test_gain_and_sign(self):
        a=np.array([0,0,0,1,1,1])
        y=np.array([1,0,1,0,0,1])
        mu=np.tile([.2,.6],(6,1))
        self.assertAlmostEqual(gain(a,y,np.ones(6),mu).mean(),-1/3)
        self.assertAlmostEqual(gain(a,y,-np.ones(6),mu).mean(),1/3)
        np.testing.assert_array_equal(summary(a,gain(a,y,np.zeros(6),mu)),0)
        np.testing.assert_array_equal(choice(np.array([[.4,.4],[.1,.8],[.6,.2]])),[.5,1,0])

    def test_no_leakage(self):
        a=np.repeat([0,1],100)
        train=halves(a,1620)
        self.assertEqual(np.bincount(a[train]).tolist(),[50,50])
        rng=np.random.default_rng(2)
        X=rng.normal(size=(200,5))
        Y=rng.integers(2,size=(200,2))
        before=list(evaluate((a,Y,X),1620))
        Y[~train]=1-Y[~train]
        after=list(evaluate((a,Y,X),1620))
        self.assertEqual([r[:4] for r in before],[r[:4] for r in after])
        self.assertNotEqual(before[0][4],after[0][4])

    def test_fallback_and_additive(self):
        a=np.repeat([0,1],4)
        y=np.array([0,1,1,1,0,1,0,0])
        x=np.zeros((8,5))
        p=predictions(x,a,y,np.array([[40,25,3,1,1],[30,19,1,0,0]]))
        np.testing.assert_allclose(p["cells"],p["overall"])
        for k in ("additive","interaction"):
            np.testing.assert_allclose(p[k],p["overall"])
