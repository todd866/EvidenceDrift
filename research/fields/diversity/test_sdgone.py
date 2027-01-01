import unittest
from scipy.stats import ttest_ind_from_stats
from sdgone import contrast, np

class Summary(unittest.TestCase):
    def test_two_samples(self):
        for a,b,n,x,y,k in [(56,19.2,57,43.2,13.6,349),(33.6,13.5,179,35.2,11.1,937)]:
            p=ttest_ind_from_stats(a,b,n,x,y,k,equal_var=False).pvalue
            delta,lo,hi,q=contrast([n,k],[a,x],[b,y],[1,-1])
            self.assertAlmostEqual(q,p,12)
            self.assertAlmostEqual(delta,(lo+hi)/2)
    def test_equal_shifts(self):
        delta,lo,hi,p=contrast([7,9,4,8],[4,7,10,13],[1,2,3,4],[1,-1,-1,1])
        np.testing.assert_allclose([delta,lo+hi,p],[0,0,1])
