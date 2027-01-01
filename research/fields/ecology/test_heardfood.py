import unittest
from itertools import combinations,product
from collections import Counter
from heardfood import allocations, signed, recover, Q


class Hearing(unittest.TestCase):
    def test_exact_display(self):
        for n in [2,4,6,8,10,12]:
            for k in range(n+1):
                for v in [Q(100*k//n,100),round(Q(k,n),2)]:
                    self.assertEqual(recover(v,n),k)
        with self.assertRaises(ValueError):
            recover(Q(3,10),2)

    def test_labeled_allocations(self):
        for m in range(1,4):
            for a,b in product(range(2*m+1),repeat=2):
                counts = Counter()
                for x,y in product(combinations(range(2*m),a),combinations(range(2*m),b)):
                    diffs = [sum((k in x)-(k in y) for k in [i,i+1]) for i in range(0,2*m,2)]
                    counts[sum(z>0 for z in diffs),sum(z<0 for z in diffs)] += 1
                self.assertEqual(counts,allocations(m,a,b))

    def test_ties(self):
        self.assertEqual(signed([0,-1,1]),(2,'3/2','1'))
        self.assertEqual(signed([1,1,1]),(3,'6','1/4'))
        self.assertEqual(signed([-1,0,3,2,2,0,1,2]),(6,'39/2','3/32'))
