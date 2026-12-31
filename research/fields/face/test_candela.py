from unittest import TestCase
from itertools import product
from candela import partial,interval,residual


class Candela(TestCase):
    def test_rounding(self):
        for triple in [(-.1,-.62,.24),(-.01,-.62,.08),(.57,-.47,-.62)]:
            lo,hi = interval(*triple)
            for offsets in product(range(-5,6),repeat=3):
                value = partial(*(x+d/1000 for x,d in zip(triple,offsets)))
                self.assertTrue(lo-1e-12<=value<=hi+1e-12)

    def test_partial(self):
        self.assertAlmostEqual(partial(-.1,-.62,.24),.0641,places=4)
        self.assertAlmostEqual(partial(.2,.4,.5),0)

    def test_extra(self):
        for v in residual(.2,.3,.4,.3**2,.4**2):
            self.assertAlmostEqual(v,partial(.2,.3,.4))
        lo,hi = residual(-.1,-.62,.24,.3981,.0875)
        self.assertTrue(0<lo<hi<.1)
