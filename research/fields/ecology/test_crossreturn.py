from itertools import product
import unittest
from crossreturn import min_hits, overlap, shared_lower


class Reach(unittest.TestCase):
    def test_rounding(self):
        for n in range(1,719):
            for pct in [35,62]:
                hits = [x for x in range(n+1) if abs(200*x-2*pct*n)<=n]
                self.assertEqual(min_hits(n,pct),min(hits,default=None))
        self.assertEqual(shared_lower(),252)

    def test_once_per_pair(self):
        g = {(1,2):{1,2},(2,1):{1,3},(2,3):{2},(3,2):{4},(4,5):{5}}
        self.assertEqual(overlap(g), (dict(same=1,cross=1,one=1),.5))

    def test_orientation(self):
        for k in range(1,8):
            c,e = overlap({(1,2):set(range(k))})
            self.assertEqual(e,sum(len(set(v))==2 for v in product([0,1],repeat=k))/2**k)
