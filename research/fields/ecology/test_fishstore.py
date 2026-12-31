import unittest
from itertools import product, permutations, combinations
from fishstore import bounds, gap


class Storage(unittest.TestCase):
    def test_graphs(self):
        # Every three by three eligibility graph, with a missing outcome.
        x = [{318:k} for k in (3,None,1)]
        y = [{318:k} for k in (None,1,3)]
        for mask in range(512):
            def ok(i,j):
                return mask & (1 << (3*i+j))
            def score(i,j):
                return gap(x[i],y[j],318,3)
            for n in range(3,-1,-1):
                pairs = [list(zip(a,b)) for a in combinations(range(3),n)
                         for b in permutations(range(3),n) if all(ok(i,j) for i,j in zip(a,b))]
                if pairs:
                    break
            lo = min(sum(score(i,j)[0] for i,j in p) for p in pairs)
            hi = max(sum(score(i,j)[1] for i,j in p) for p in pairs)
            self.assertEqual(bounds(range(3),range(3),ok,score),(n,lo,hi))

    def test_gaps(self):
        for x,y in product((1,2,3,None),repeat=2):
            values = [int(a>=2)-int(b>=2) for a,b in product((x,) if x else (1,3),
                                                               (y,) if y else (1,3))]
            self.assertEqual(gap({1:x},{1:y},1,2),(min(values),max(values)))

    def test_no_reuse(self):
        self.assertEqual(bounds([0],[1,2,3],lambda a,b:True,
                                lambda a,b:(b,b)),(1,1,3))
