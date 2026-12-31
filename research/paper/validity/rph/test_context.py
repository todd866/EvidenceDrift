from fractions import Fraction as F
import itertools
import unittest

from context_bounds import HIGH, Split, covariance, sharp, reversals


class ContextTests(unittest.TestCase):
    def test_moments_and_sharpness(self):
        r, groups = sharp(HIGH)
        self.assertEqual(r, F(529,1090))
        self.assertEqual(sum(w for w,s,t in groups),1)
        self.assertEqual(sum(w*s for w,s,t in groups)*2180,300)
        self.assertEqual(sum(w*t for w,s,t in groups)*2180,1095)
        self.assertEqual(sum(w*s*t for w,s,t in groups)*2180**2,555900)
        self.assertEqual(covariance(HIGH)*2180**2,227400)
        self.assertEqual(groups[1][1]-groups[0][1],r)
        self.assertEqual(groups[1][2]-groups[0][2],r)

    def test_strict(self):
        for strict, n, bound in [(True,4336,F(4563,8965)),(False,4412,F(1331,2622))]:
            cases = list(reversals(HIGH, strict))
            self.assertEqual(len(cases),n)
            self.assertEqual(min(x[0] for x in cases),bound)
            for _,x,y in cases:
                self.assertEqual(HIGH.minus(x),y)
                self.assertTrue(all(min(z.values())>0 for z in (x,y)))
                self.assertTrue(all(covariance(z)<0 if strict else covariance(z)<=0
                                    for z in (x,y)))

    def test_small_brute_force(self):
        total = Split(8,7,7,8)
        for strict in (False,True):
            expected = set()
            for cells in itertools.product(*(range(1,i) for i in total.values())):
                x = Split(*cells)
                y = total.minus(x)
                if x.volume*y.size >= y.volume*x.size:
                    continue
                if all(covariance(z)<0 if strict else covariance(z)<=0 for z in (x,y)):
                    expected.add(x)
            self.assertTrue(expected)
            self.assertEqual({x for _,x,y in reversals(total, strict)},expected)
