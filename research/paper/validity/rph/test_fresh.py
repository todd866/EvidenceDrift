from unittest import TestCase
from fresh import SGA, limits, pool, mkh, assess


class Fresh(TestCase):
    def test_sharp(self):
        # Assign 0, 1 or 2 affected infants to each twin pair independently.
        from itertools import product
        for s,t in product(range(5),repeat=2):
            feasible={}
            for v in product(*([range(2)]*s+[range(3)]*t)):
                feasible.setdefault(sum(v),set()).add(sum(x>0 for x in v))
            for e in feasible:
                for m in range(s+2*t-e+1):
                    lo,hi=limits(e,t,s,m)
                    union=set.union(*(feasible[k] for k in range(e,e+m+1)))
                    self.assertEqual(union,set(range(lo,hi+1)))
        with self.assertRaises(ValueError):
            limits(4,1,1)

    def test_grade(self):
        for rows,expected in [(SGA,(.51,.30,.88)),(SGA[1:],(.45,.22,.93)),
                              (SGA[:1]+SGA[2:],(.51,.26,.97)),(SGA[2:],(.43,.17,1.11))]:
            self.assertEqual(tuple(round(x,2) for x in pool(rows)[:3]),expected)
        self.assertGreater(mkh(SGA)[1],1)

    def test_sensitive(self):
        n,low,high,upper,k,witness=assess()
        self.assertEqual((n,k,witness[0]),(5265,4559,8))
        self.assertLess(high,1)
        self.assertGreater(upper,1)
        self.assertEqual(assess(omit=(1,))[-1][0],2)
