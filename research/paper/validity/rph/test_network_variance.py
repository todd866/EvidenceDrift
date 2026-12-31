from math import log
from unittest import TestCase
import numpy as np
from network_variance import cluster, limits, recover, table_bar, read_bar, MIS, OPEN


class Network(TestCase):
    def test_residual_formula(self):
        for arm in [MIS,OPEN]:
            sizes,counts = [],[]
            for m,n,k in arm:
                sizes.extend([m]*n)
                counts.extend([k//n+(i < k%n) for i in range(n)])
            p = sum(counts)/sum(sizes)
            resid = sum((y-m*p)**2 for y,m in zip(counts,sizes))
            v = len(sizes)/(len(sizes)-1)*resid/(sum(counts)*(1-p))**2
            self.assertAlmostEqual(v,cluster(arm,counts))

    def test_stress(self):
        for c,n,k in [(0,1979,918),(1,1845,811)]:
            theta,v = limits(c)
            self.assertEqual(len(v),n)
            self.assertEqual(sum(theta+1.96*np.sqrt(v)>=0),k)
            self.assertGreater(min(v),.0802)
            self.assertGreater(theta,-.868)
            self.assertTrue(all(theta+1.96*np.sqrt(v+.1179)>0))

    def test_inverse(self):
        self.assertEqual(recover((1020,1122.5,1224),21,26),[(6,2)])
        self.assertEqual(recover((1007,1185,1362),27,48),[(3,0)])
        self.assertAlmostEqual(table_bar(3,27,0,48)[1],log(3.5*48.5/(24.5*.5)))

    def test_channels(self):
        image = np.full((10,2000,3),255,dtype=np.uint8)
        image[4,1806:1938,:2] = 0
        image[2:7,1870:1875,:2] = 0
        self.assertEqual(read_bar(image,"F",4),(1806,1872,1937))
        with self.assertRaises(ValueError):
            read_bar(image,"F",4,True)

    def test_star(self):
        from network_variance import pooled, reml
        groups = [[(1627,1724,1821),(1636,1729,1822),(1758,1854.5,1952)],
                  [(1806,1872,1937)],[(1515,1721.5,1928),(1714,1812,1909)]]
        estimate = reml(groups)
        self.assertAlmostEqual(estimate,.12147,places=5)
        self.assertEqual(estimate, reml([groups[0],[(1500,1800,2100)],groups[2]]))
        for g, expected in zip(groups,[(1691,1768.5,1846),(1757,1872,1987),(1670,1788,1906)]):
            np.testing.assert_allclose(pooled(g,estimate),expected,atol=2)
        with self.assertRaises(ValueError):
            reml([groups[1]])
