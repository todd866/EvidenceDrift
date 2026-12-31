import unittest
from fractions import Fraction as F
from septum_scope import contrasts, feasible


class TestScope(unittest.TestCase):
    def test_cells(self):
        for n in range(2, 12):
            for k in range(1, n):
                for e in range(n+1):
                    self.assertEqual(list(feasible(n,k,e)),
                                     [x for x in range(k+1) if 0 <= e-x <= n-k])
        for args in ((3,0,2),(3,3,2),(3,1,4)):
            with self.assertRaises(ValueError):
                feasible(*args)

    def test_trial(self):
        rows = list(contrasts((39,15,12),(40,13,14)))
        self.assertEqual(len(rows), 182)
        self.assertEqual((min(r[2] for r in rows), max(r[2] for r in rows)), (-1,F(4,5)))
        self.assertEqual(min((i,a,b) for a,b,s,o,i in rows if s>0),
                         (F(1307,14040),7,6))
