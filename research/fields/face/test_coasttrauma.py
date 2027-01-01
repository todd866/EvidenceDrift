import unittest
from itertools import combinations
from fractions import Fraction as F
from coasttrauma import all_middle,contrast

class Counts(unittest.TestCase):
    def test_phase(self):
        def share(n,k,middle):
            good=total=0
            for ids in combinations(range(n),k):
                total+=1
                good+=max(ids)<middle
            return F(good,total)
        self.assertEqual(all_middle(5,1),share(36,5,29)*share(35,1,26))
        self.assertEqual(all_middle(2,1),share(36,2,29)*share(35,1,26))

    def test_reverse(self):
        a,b,d,lo,hi=contrast(3,71,2,62)
        self.assertEqual(contrast(2,62,3,71),(b,a,-d,-hi,-lo))
        self.assertGreater(d,0)
        self.assertLess(contrast(3,71,3,62)[2],0)
