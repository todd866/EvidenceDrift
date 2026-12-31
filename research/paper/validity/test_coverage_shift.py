import unittest
from coverage_shift import np,dl,effects
class Effects(unittest.TestCase):
    def test_scalar_reference(self):
        # Equal and unequal errors, no heterogeneity, large heterogeneity, missing.
        v=np.array([[[.1,.5],[.1,.5],[.1,.5]],[[1,.2],[-1,.1],[.5,.1]],
                    [[.4,.07],[np.nan,np.nan],[.1,.15]]])
        for z,y in zip(v,effects(v)):
            x=[(float(a),float(b)) for a,b in z if np.isfinite(a)]
            self.assertAlmostEqual(y[0],dl(x)[0])
            self.assertAlmostEqual(y[1],sum(g for g,s in x)/len(x))
            self.assertAlmostEqual(y[2],sum(g/s**2 for g,s in x)/sum(1/s**2 for g,s in x))
