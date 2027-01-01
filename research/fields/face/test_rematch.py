import unittest
import numpy as np
from rematch import clock,partitions,predict

class Rematch(unittest.TestCase):
    def test_rematch(self):
        ids=np.array([[0,1],[1,0],[1,2],[3,4],[0,2]])
        folds=list(partitions(ids))
        self.assertEqual(len(folds),4)
        np.testing.assert_array_equal(sum(test.astype(int) for train,test in folds),np.ones(5))
        train,test=next((a,b) for a,b in folds if b[0])
        self.assertEqual(np.flatnonzero(train).tolist(),[3])
        self.assertEqual(np.flatnonzero(test).tolist(),[0,1])

    def test_training(self):
        X=np.ones((5,1))
        train=np.arange(5)<4
        for outcome in [0,1]:
            y=np.array([0,1,1,1,outcome])
            self.assertAlmostEqual(predict(X,y,train,~train)[0],.75)

    def test_clock(self):
        rate,p=clock(np.full(10,60.),5)
        self.assertAlmostEqual(rate*60,np.log(2))
        np.testing.assert_allclose(p,.5)
