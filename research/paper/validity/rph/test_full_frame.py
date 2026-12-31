import unittest
from fractions import Fraction as F
from full_frame import before,standardized,OUT
from visibility import stages


class Frame(unittest.TestCase):
    def test_date(self):
        self.assertEqual(before('2018-01-01','2018-01-29'),'same_or_later')
        self.assertEqual(before('2018-01-01','2018-02'),'early')
        self.assertEqual(before('2018-01-01',''),'unknown')

    def test_overlap(self):
        def trial(i,g,v):
            return dict(industry=i,g=g,**dict.fromkeys(OUT,v))
        rows=[trial(1,'a',1),trial(0,'a',0),trial(0,'a',0),trial(1,'b',0),trial(0,'b',1),trial(1,'c',1)]
        n,d=standardized(rows,['g'])
        self.assertEqual(n,[3,2])
        self.assertEqual(d['numeric_L'],[F(2,5),F(3,5)])
        self.assertEqual(standardized(rows[-1:],['g']),([0,0],{}))

    def test_inconsistent(self):
        with self.assertRaises(ValueError):
            stages([dict(numeric_L=1,results=0)])
