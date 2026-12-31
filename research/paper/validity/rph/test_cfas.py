from unittest import TestCase
from cfas import FIG, ALT, pool, split, sensitivity, effect


class Cfas(TestCase):
    def test_published(self):
        r = pool(FIG)
        self.assertEqual([round(x,2) for x in r[:5]],[.78,.41,1.48,16.29,.26])
        self.assertEqual(round(100*r[5]),88)
        self.assertEqual([round(100*x,1) for x in r[6:]],[36.1,25.3,38.7])
        self.assertGreater(effect(FIG[1])[0],0)
        self.assertLess(effect(ALT[1])[0],0)

    def test_swap(self):
        rev = [(c,m,a,n) for a,n,c,m in FIG]
        a,b = pool(FIG),pool(rev)
        for i,j in [(0,0),(1,2),(2,1)]:
            self.assertAlmostEqual(a[i]*b[j],1)
        self.assertAlmostEqual(split(FIG)[0]*split(rev)[0],1)
        self.assertAlmostEqual(pool(ALT)[0],.73598,places=5)

    def test_bounds(self):
        rows = list(sensitivity())
        self.assertEqual(len(rows),16500)
        self.assertTrue(all(r[1]<1<r[2] and r[5]>.78 and r[6]<1 for r in rows))
        self.assertTrue(any(r[8]>1 for r in rows))
        self.assertTrue(any(r[8]<1 for r in rows))
        with self.assertRaises(ValueError):
            pool(FIG[:1])
