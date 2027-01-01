import unittest
from itertools import combinations
from fractions import Fraction
from nutclaims import compatible, ref, ranks, se


class Transfers(unittest.TestCase):
    def test_independent_partition(self):
        # Ordered positive compositions via five breaks, sorted after creation.
        profiles = set()
        for cuts in combinations(range(1,18),5):
            x = tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(18,))))
            if max(x)<=10:
                profiles.add(x)
        self.assertEqual(len(profiles),54)
        keep = set()
        for x in profiles:
            # Standard tie correction for ranks 1..7.
            d = (1,)+x
            t = [d.count(i) for i in set(d)]
            var = 140-sum((k**3-k)/12 for k in t)
            if round((28-(1+d.count(1)))/var**0.5,3)==1.980:
                keep.add(x)
        self.assertEqual(keep,{x for x,p in compatible()})
        self.assertEqual(len(keep),7)
        self.assertEqual({sum(x[-2:]) for x in keep},{11,12,13})

    def test_rank(self):
        self.assertEqual(ranks([0,-1,1,1,1,2,6,7]),[5,5,5,5,10,12,14])
        self.assertEqual({p for x,p in compatible()},{Fraction(10,128)})
        self.assertEqual(ref([1]*6)[1],Fraction(2,64))

    def test_divisor(self):
        self.assertEqual(round(se([1],90),3),.100)
        self.assertEqual(round(se([1],81),3),.105)
        self.assertFalse(any(round(se(x,90),3)==.858 for x,p in compatible()))
