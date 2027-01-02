import os
import unittest
from adultshape import *


class Adult(unittest.TestCase):
    def test_support(self):
        for s,counts in enumerate(((511,641),(482,291))):
            for n,c in enumerate(counts):
                x = read(os.environ['SHAPE_ROOT'],s,n)
                self.assertEqual(((x[:,0]>=30)&(x[:,0]<=40)).sum(),c)
                self.assertEqual(set(x[:,0]),set(range(20,46)))

    def test_equal_ages(self):
        x = np.array([[30,4],[30,4],[31,9]])
        self.assertAlmostEqual(np.exp(standard(x,30,31))[0],6)
        with self.assertRaises(ValueError):
            standard(x,30,32)

    def test_ratio(self):
        for s in (0,1):
            for n in (0,1):
                x = read(os.environ['SHAPE_ROOT'],s,n)
                for i,j in [(6,5),(10,6),(7,8)]:
                    a = standard(x)
                    q = np.column_stack((x[:,0],x[:,1+i]/x[:,1+j]))
                    self.assertAlmostEqual(a[i]-a[j],standard(q)[0])

    def test_adjustment(self):
        rng = np.random.default_rng(42)
        samples = []
        for t in (0,1):
            z = rng.normal(size=(110,2)) + t
            y = z@np.array([.2,.7]) + .25*t
            samples.append(np.column_stack((np.repeat(range(30,41),10),np.exp(z),np.exp(y))))
        self.assertAlmostEqual(adjusted(samples)[0],.25)
