import unittest
import numpy as np
from rank_loss import calibrate,run


class RankLoss(unittest.TestCase):
    def test_negative_slope_and_constant(self):
        train={('A',i):np.array([[0,i,2,0],[0,8-i,3,0]]) for i in range(5)}
        test={('B',i):np.array([[0,i,i,0],[0,1,2,0]]) for i in range(5,9)}
        out=calibrate(train,test)
        np.testing.assert_allclose(out['B',8]-out['B',5],[.003,.003])
        for row in list(run(train,test))[:2]:
            self.assertEqual(row[5],0)
            self.assertEqual(row[8],0)

    def test_no_pairs(self):
        results=list(run({},{}))
        self.assertEqual(len(results),4)
        self.assertTrue(all(len(row)==14 and row[4]==0 for row in results))

    def test_pair_regret(self):
        from pair_error import paired
        rows={('A',i):np.full((2,4),i) for i in (1,3)}
        methods=[{k:np.array([0,k[1]*s]) for k in rows} for s in (1,0,-1)]
        n,errors,loss=paired(rows,methods)
        self.assertEqual(n,1)
        np.testing.assert_allclose(errors,[0,2,4])
        np.testing.assert_allclose(loss,[0,1,2])
