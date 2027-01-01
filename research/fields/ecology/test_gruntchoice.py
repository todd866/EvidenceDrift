import os
import unittest
from math import comb
from gruntchoice import exact, read, paired


class Choices(unittest.TestCase):
    def test_paper(self):
        animals = read(os.environ["TABLE"])
        for t, target in [("RG",(8,8,10,6)), ("Control",(4,7,7,8)), ("Silence",(0,8,8,7))]:
            rows = [a[t] for a in animals]
            self.assertEqual((sum(s=="Right" for s,a,f in rows),
                              sum(a=="Right" for s,a,f in rows),
                              sum(a==(s if s!="NA" else "Right") for s,a,f in rows),
                              sum(f==(s if s!="NA" else "Right") for s,a,f in rows)), target)

    def test_independent_convolution(self):
        # First count right approaches, then distribute speakers hypergeometrically.
        base = [0,1,1]+[2]*8+[3]
        counts = [1]
        for r in base:
            counts = [(3-r)*a+r*b for a,b in zip(counts+[0],[0]+counts)]
        for slots in (4,8):
            hist = [0]*13
            for k,n in enumerate(counts):
                for b in range(max(0,k+slots-12), min(k,slots)+1):
                    hist[12-k-slots+2*b] += n*comb(k,b)*comb(12-k,slots-b)
            self.assertEqual(hist,exact(base,slots))

    def test_fixed(self):
        self.assertEqual(sum(exact([1]*8+[0]*4,8,1)[10:]),33)

    def test_pairs(self):
        self.assertEqual(paired([True]*4,[False]*4), (4,0,0.125))
