import unittest
from ivf_cycles import ARMS, cases, mh, rates, witness, output
from ivf_gee import A,B,compatible,grid,squares,variance


class Counts(unittest.TestCase):
    def test_review(self):
        cc,_,pooled,*_=list(cases())
        for (_,rows),expected in [(cc,(.12,.03,.51)),(pooled,(.47,.31,.72))]:
            self.assertEqual(tuple(round(x,2) for x in mh(rows)),expected)

    def test_witnesses(self):
        for r in range(3):
            for s in range(3):
                groups=[witness(arm,(0,0,k)) for arm,k in zip(ARMS,[r,s])]
                for group,(_,early,late) in zip(groups,ARMS):
                    for t,expected in enumerate([early,late]):
                        self.assertEqual(tuple(len(g[t]) for g in group),expected)
                        self.assertEqual(len(set.union(*(g[t] for g in group))),sum(expected))
                    self.assertFalse(group[1][0] & group[1][1])
                self.assertEqual(rates(groups,2),(6-r,253,5-s,266))
        with self.assertRaises(ValueError):
            witness(ARMS[1],(0,1,0))

    def test_bounds(self):
        self.assertEqual([row[:2] for row in grid() if row[-1]],[[6,5]])
        i,j,k,l,p=compatible()
        self.assertEqual(round(p,3),.712)
        # Verify sandwich calculation by a separate cluster-by-cluster sum.
        for (depth,n,e,f),x,y in [(A,i,j),(B,k,l)]:
            sizes=[sum(c>t for c in depth) for t in range(depth[0])]
            for _ in range(sum(depth)-n):
                sizes[sizes.index(2)]=1
            for size in [x]*f+[y]*(e-f):
                sizes.remove(size)
            errors=[(1-size*e/n)**2 for size in [x]*f+[y]*(e-f)]
            errors.extend((size*e/n)**2 for size in sizes)
            self.assertAlmostEqual(sum(errors)/e**2,
                variance((depth,n,e,f),e,f*x+(e-f)*y,squares(depth)-3*(sum(depth)-n)))
