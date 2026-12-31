import unittest
import night as n
from fractions import Fraction


class Reports(unittest.TestCase):
    def test_orientation(self):
        for k,p in n.PAPER.items():
            a,b = [n.reconcile(p,n.REGISTRY[k],i) for i in (False,True)]
            self.assertTrue(a[-1] and b[-1])
            if k == "Under-triage":
                self.assertEqual(a,("overlap",)*3+(False,True))
            elif k == "Over-triage":
                self.assertEqual(b,("overlap","overlap","tie only",True,True))
            else:
                self.assertEqual(a,b)
                self.assertEqual(a[:3],("apart",)*3)
        self.assertEqual(n.relation("0.0","0.2"),"apart")

    def test_joint(self):
        cells = set(n.partitions())
        self.assertEqual(len(cells),9204)
        self.assertEqual({a[0]+a[2] for a,b in cells},set(range(274)))
        for a,b in cells:
            self.assertEqual((sum(a),sum(b)),(819,919))
            self.assertEqual(tuple(x+y for x,y in zip(a,b)),(235,827,38,638))
        self.assertIn(((101,396,19,303),(134,431,19,335)),cells)
        self.assertIn(((119,378,19,303),(116,449,19,335)),cells)
        self.assertEqual(n.mortality_gap(((0,516,0,303),(235,311,38,335))),Fraction(-273,919))
        with self.assertRaises(ValueError):
            list(n.partitions(deaths=1))
