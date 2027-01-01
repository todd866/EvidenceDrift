from itertools import permutations, product
from unittest import TestCase
from boatbalance import limits, gap, grid, F


class Balance(TestCase):
    def test_graphs(self):
        edges = list(permutations(range(4),2))
        for mask in product([0,1],repeat=12):
            e = {edge for edge,on in zip(edges,mask) if on}
            single = {(i,j) for i,j in e if (j,i) not in e}
            out = [sum(i==k for i,j in e) for k in range(4)]
            inc = [sum(j==k for i,j in e) for k in range(4)]
            h = [x+y for x,y in zip(out,inc)]
            self.assertEqual(sum(x*x-y*y for x,y in zip(out,inc)),
                             sum(h[i]-h[j] for i,j in single))
            self.assertLessEqual(abs(sum(out[i]-inc[i] for i in [0,1])),len(single))
            self.assertLessEqual(abs(sum(h[i]-h[j] for i,j in single)),4*len(single))

    def test_report_noise(self):
        # Marginal observed ties appear with probability .1 or .8.
        # Enumerate 64 possible observations for each of 64 true graphs.
        edges = list(permutations(range(3),2))
        def contrast(v):
            out = [sum(z for (i,j),z in zip(edges,v) if i==k) for k in range(3)]
            inc = [sum(z for (i,j),z in zip(edges,v) if j==k) for k in range(3)]
            return sum(x*x-y*y for x,y in zip(out,inc))
        graphs = list(product([0,1],repeat=6))
        for truth in graphs:
            avg = 0
            for obs in graphs:
                weight = 1
                for a,b in zip(truth,obs):
                    p = 1+7*a
                    weight *= p if b else 10-p
                avg += weight*contrast(obs)
            self.assertEqual(avg,490000*contrast(truth))

    def test_examples(self):
        self.assertEqual(gap(),206)
        for f,w,ok in [(2,0,True),(4,0,False),(6,5,True),(6,8,True)]:
            r,c,v,_ = limits(F(f,1000),F(f,1000),F(w,10))
            self.assertEqual(c>=206,ok)
            self.assertEqual(v>=15177,ok)

    def test_independent(self):
        fits = [v for v in grid(0) if v[1]>=206 and v[2]>=15177.4168]
        self.assertEqual(len(fits),563)
        self.assertEqual({v[3] for v in fits},{0})
