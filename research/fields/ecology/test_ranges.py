from unittest import TestCase
from ranges import np, edge, groups, km, overlaps


class Shore(TestCase):
    def test_isolated(self):
        z = np.array([[-2,1,-1],[-2,1,1],[-2,-1,1]])
        self.assertEqual(edge(z,0).tolist(),[[True,False,False],[True,False,False],[False,True,False]])
        self.assertFalse(edge(z,-3).any())

    def test_links(self):
        self.assertAlmostEqual(float(km(0,0,0,1)),111.195,places=3)
        sites = dict(a=(0,0),b=(0,.08),c=(0,.16),d=(0,.5))
        self.assertEqual(sorted(map(len,groups(sites,10))),[1,3])
        self.assertEqual(len(groups(sites,5)),4)

    def test_overlap(self):
        self.assertTrue(overlaps(dict(MIN_AGE=105,MAX_AGE=130)))
        self.assertTrue(overlaps(dict(MIN_AGE=91,MAX_AGE=95)))
        self.assertFalse(overlaps(dict(MIN_AGE=106,MAX_AGE=120)))
