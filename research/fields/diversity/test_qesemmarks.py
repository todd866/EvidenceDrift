from fractions import Fraction
from itertools import combinations
from pathlib import Path
import os
import unittest
from qesemmarks import bounds, digitize


class Evidence(unittest.TestCase):
    def setUp(self):
        self.pdf=Path(os.environ['QPDF'])
        self.rows=digitize(self.pdf)

    def test_graph(self):
        self.assertEqual(self.rows,[[0,1,2,17,35,41,55,59,62],[0,1,1,22,48,59]])
        for t in (75,110):
            for scale in (6.48,6.50):
                self.assertEqual(digitize(self.pdf,t,1019,scale),self.rows)

    def test_enumerate(self):
        # Independent check of all 6435 assignments of seven extra bones.
        m=[v for part in (slice(3),slice(3,None)) for r in self.rows for v in r[part]]
        for cap in (20,21,30,58,59,62):
            low,high=[],[]
            for extra in combinations(range(15),7):
                k=[2+(i in extra) for i in range(15)]
                if any(v>cap*n for v,n in zip(m,k)):
                    continue
                a=sum(k[:6])
                b=37-a
                low.append(Fraction(sum(-(-v//cap) for v in m[6:]),b)-Fraction(5,a))
                high.append(1-Fraction(4,a))
            self.assertEqual(bounds(self.rows,cap),(min(low),max(high)) if low else None)

    def test_boundary(self):
        self.assertGreater(bounds(self.rows,58)[0],0)
        self.assertLess(bounds(self.rows,59)[0],0)
        self.assertEqual(bounds(self.rows,62,2)[0],Fraction(13,33))
