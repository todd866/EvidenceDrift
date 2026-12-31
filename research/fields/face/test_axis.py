import unittest
from itertools import product
from axis import bh, join


class Axis(unittest.TestCase):
    def test_bh(self):
        for ps in product((0,.002,.006,.009,.1),repeat=4):
            ordered = sorted(ps)
            expected = []
            for p in ps:
                adjusted = min(4*v/j for j,v in enumerate(ordered,1) if v>=p)
                expected.append(adjusted<=.01)
            self.assertEqual(bh(ps),expected)

    def test_join(self):
        m = [('rs9366426','6','22064639','CASC15','T/C')]
        r = [(None,6,22064639,'CASC15','T/C')]
        self.assertEqual(list(join(m,r)),[(m[0],r[0])])
        with self.assertRaises(KeyError):
            list(join(m,[(None,6,22064639,'CASC15','C/T')]))

    def test_boundary(self):
        ps = [0]*12+[.0019,.0038,.004,.0044]+[.011]*25
        self.assertEqual(sum(bh(ps)),13)
