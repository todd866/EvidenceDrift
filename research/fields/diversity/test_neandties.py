import unittest
from itertools import product
from math import prod
from neandties import scores, stats, wins


class Checks(unittest.TestCase):
    def test_direct_enumeration(self):
        for n in (1, 3, 5):
            for p, q in ((.7,.7), (.8,.7), (.4,.9)):
                counts = [0.]*5
                pmfs = [scores(n, v) for v in (p,p,q,q)]
                for s in product(range(n+1), repeat=4):
                    labels = [i//2 for i, x in enumerate(s) if x == max(s)]
                    k = 4 if len(set(labels)) > 1 else labels[0]+2*(len(labels)>1)
                    counts[k] += prod(f[x] for f,x in zip(pmfs,s))
                for x,y in zip(counts,wins(n,p,q)):
                    self.assertAlmostEqual(x,y)
                self.assertAlmostEqual(sum(counts),1)

    def test_unchanged_winners(self):
        for s in product(range(4), repeat=5):
            if s.count(max(s)) == 1 and s.index(max(s)) != 2:
                self.assertEqual(s.index(max(s)), max((0,1,3,4),key=s.__getitem__))

    def test_fraction(self):
        # If omitted ties are T, the denominator is all plotted tracts plus T.
        for delta in product((-2,0,2),repeat=5):
            b = [v+d for v,d in zip((124.5,87.5,72.5,23.5,15.5),delta)]
            _,_,ratio,t,f = stats(b)
            self.assertGreater(ratio,1.77)
            self.assertAlmostEqual(sum(b[:2]),sum(b[2:])+t)
            self.assertGreaterEqual(f,.2175)
