import unittest
from selection import standard, share, interval

class Selection(unittest.TestCase):
    def test_equal_rates_with_mix_shift(self):
        rows=[('INDUSTRY',1,(1,))]*9+[('OTHER',1,(1,))]+[('INDUSTRY',0,(0,))]+[('OTHER',0,(0,))]*9
        self.assertEqual(standard(rows,1,1),(2,10,10,90,10,80,50,50,0))
        self.assertIsNone(standard(rows,1,2))
        self.assertEqual(standard(rows+[('OTHER',1,(2,))],1,1),standard(rows,1,1))

    def test_weight_and_covariance(self):
        strata={'a':[1,2],'b':[3,4]}
        pop={'a':6,'b':2}
        a=share(strata,pop,{1,2},{1,2,3,4})
        self.assertEqual(interval(strata,pop,a),[75]*3)
        b=share(strata,pop,{1,3},{1,2,3,4})
        self.assertEqual(interval(strata,pop,b,b),[0]*3)
        self.assertGreater(interval(strata,pop,b)[2],50)
        with self.assertRaises(ValueError):share(strata,pop,{1},set())
