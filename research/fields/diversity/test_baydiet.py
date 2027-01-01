from baydiet import F, exact, sums, diff
from itertools import combinations, product
import unittest

class Reassignment(unittest.TestCase):
    def test_duplicates(self):
        self.assertEqual(sums([1,1,3],2),{2:1,4:2})

    def test_brute(self):
        groups=[([F(1),F(2)],[F(1),F(4)],F(1,3)),([F(1)],[F(1),F(5)],F(2,3))]
        def choices(a,b,w):
            for ids in combinations(range(len(a+b)),len(b)):
                yield w*diff([x for i,x in enumerate(a+b) if i not in ids],
                             [x for i,x in enumerate(a+b) if i in ids])
        observed=sum(w*diff(a,b) for a,b,w in groups)
        vals=[sum(v) for v in product(*(choices(*g) for g in groups))]
        tail=sum(abs(v)>=abs(observed) for v in vals)
        self.assertEqual(exact(groups),(float(observed),len(vals),tail,tail/len(vals)))
