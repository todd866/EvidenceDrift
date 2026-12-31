import unittest
from fractions import Fraction
from adjacent import scan,verdict


class Arithmetic(unittest.TestCase):
    def test_pairs(self):
        s='50.5% [280/574] and 171 of 235 participants (72.8%) or 1,000/2,000 [50·0%]'
        self.assertEqual([r[1:] for r in scan(s)],[
            [280,574,'50.5','large'],[171,235,'72.8','fits'],[1000,2000,'50.0','fits']])
        self.assertFalse(scan('HR 0.50 (95% CI) and 2/4 vs 3/4. 50% (confidence)'))
        self.assertEqual(verdict(1,16,'6.2'),'fits')
        self.assertEqual(verdict(1,16,'6.3'),'fits')
        self.assertEqual(verdict(1,16,'6.30'),'small')
        self.assertEqual(verdict(0,0,'0'),'invalid')
        self.assertEqual(verdict(7,6,'90'),'invalid')

    def test_exact(self):
        for n in range(1,65):
            for k in range(n+1):
                for p in ('0','12','12.0','12.50','100'):
                    e=abs(Fraction(100*k,n)-Fraction(p))
                    threshold=Fraction(1,2*10**len(p.partition('.')[2]))
                    self.assertEqual(verdict(k,n,p),'fits' if e<=threshold else
                                     'large' if e>=1 else 'small')


class Separation(unittest.TestCase):
    def test_identity(self):
        from ascertain import split
        a,b=(853,887,977),(969,999,1173)
        total,conditional,coverage,within,lo,hi=split(a,b)
        self.assertEqual(total,coverage+within)
        self.assertLess(conditional,0)
        self.assertGreater(total,0)
        self.assertLess(lo,0)
        self.assertGreater(hi,0)
        self.assertEqual(split(b,a),(-total,-conditional,-coverage,-within,-hi,-lo))
        with self.assertRaises(ValueError):
            split((5,4,8),a)
