from math import log2
import os
import unittest
from labelmap import *


class Label(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ds = list(tables(os.environ['TABLE_XML']))

    def test_denominators(self):
        self.assertEqual(len(self.ds),13)
        for d in self.ds:
            self.assertEqual([sum(subset(d,s).values()) for s in range(3)],[3533,1442,876])
            self.assertEqual(highest(subset(d,1)),[7,78,36])
            self.assertEqual(highest(subset(d,2)),[39,304,420])

    def test_direct_formula(self):
        for d in self.ds:
            n = sum(d.values())
            p = Counter()
            q = Counter()
            for (_,i,j),v in d.items():
                p[i] += v
                q[j] += v
            direct = 0
            for i,j in product(p,q):
                cell = sum(d[s,i,j] for s in range(3))
                if cell:
                    direct += cell/n*log2(cell*n/(p[i]*q[j]))
            self.assertAlmostEqual(direct,info(d,1,2))
            self.assertAlmostEqual(info(d,1,2,(0,)),sum(sum(subset(d,s).values())/n*
                info(subset(d,s),1,2) for s in range(3)))

    def test_resolution(self):
        for d in self.ds:
            # Fine coordinates shared within quartile vs disjoint by site.
            shared = {(s,l,q,3*q):n for (s,l,q),n in d.items()}
            separate = {(s,l,q,3*q+s):n for (s,l,q),n in d.items()}
            self.assertGreater(info(shared,1,0,(3,)),.106)
            self.assertAlmostEqual(info(separate,1,0,(3,)),0)
            for fine in (shared,separate):
                self.assertEqual({(s,l,k//3):n for (s,l,q,k),n in fine.items()},d)

    def test_rounding(self):
        self.assertEqual(compatible(65,['0','1.5','38.5','60.0']),[(0,1,25,39)])
