import unittest
import numpy as np
from clinic_learning import folds,score,compare,sample,predict,FEATURES


class Learning(unittest.TestCase):
    def test_isolation(self):
        train={('A',1):None,('B',2):None,('C',3):None}
        self.assertEqual(list(folds(train,{('A',2):None})),[([('C',3)],[('A',2)])])
        records={('A',i):dict.fromkeys(FEATURES,i) for i in range(10)}
        rows=sample(records,records)
        self.assertEqual(len(rows),9)
        test={('B',10):np.ones((2,4))}
        before=predict(rows,test,'ridge')
        test['B',10][1]=99
        np.testing.assert_equal(before,predict(rows,test,'ridge'))

    def test_orientation(self):
        a,b=('A',1),('A',2)
        test={a:np.array([[2,1,4,5],[2,1,6,8]]),b:np.array([[2,5,1,2],[3,7,2,1]])}
        result=list(compare(predict({},test,'carry'),test))
        self.assertEqual([r[7] for r in result],[-6,4,7])
        tied={a:np.array([1,4]),b:np.array([1,1])}
        self.assertEqual(list(compare(tied,test))[1][7:9],[2,''])
        np.testing.assert_equal(score([0,1],[0.0000001,0]),[0,1])

    def test_benchmark(self):
        from clinic_benchmark import compare_lag
        train={('A',i):np.full((2,4),float(i)) for i in range(1,6)}
        test={('B',9):np.array([[5.,1,5,5],[3.,3,4,3]]),
              ('B',8):np.array([[1.,3,1,1],[2.,1,1,1]])}
        rows=list(compare_lag(train,test))
        self.assertEqual(rows[0][1][7],2)
        self.assertEqual(rows[3][1][7],0)
