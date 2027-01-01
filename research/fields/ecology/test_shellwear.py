import os
import unittest
from shellwear import load,Path,assignments,score,neighbours,np


class Wear(unittest.TestCase):
    def test_labels(self):
        y=assignments()
        self.assertEqual(len(np.unique(y,axis=0)),90090)
        np.testing.assert_array_equal(y[0],[0]*5+[1]*4+[2]*4)
        for k,n in enumerate([5,4,4]):
            self.assertTrue(((y==k).sum(1)==n).all())

    def test_ties(self):
        nn=neighbours(np.ones((3,3)),np.eye(3,dtype=bool))
        np.testing.assert_array_equal(score(nn,np.array([[0,0,1],[1,1,1]])),[1,3])

    def test_blocks(self):
        ids,blocks=load(Path(os.environ['WEAR_DIR']))
        self.assertEqual([sum(b[ids.index('220')]==b[ids.index('614')]) for b in blocks],[0,5,0,1])
        self.assertEqual([sum(b[ids.index('220')]==b[ids.index('223')]) for b in blocks],[1,3,2,3])
        self.assertTrue(np.all((blocks[1]=='None').sum(1)%6==0))
