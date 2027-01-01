from unittest import TestCase
import numpy as np
from shorecarry import choices,need,workload


def linked(d,walk,radius,sites,cap):
    # Directly enumerate feasible gatherings and flood from the first site.
    adj = np.eye(4,dtype=bool)
    for col in d.T:
        for mask in range(1,16):
            g = [j for j in range(4) if (1<<j)&mask]
            if any(col[j]>walk for j in g):
                continue
            n = sum(1 for j in g if (sites>>j)&1 and col[j]<=radius)
            if n*cap>=2*len(g):
                adj[np.ix_(g,g)] = True
    return (adj@adj@adj)[0].all()


class Supply(TestCase):
    def test_graph(self):
        for seed in range(4):
            d = np.random.default_rng(seed).integers(1,8,(4,6))
            options = choices(d,5)
            for sites in range(16):
                for cap in (2,3,4,8):
                    r = need(options,sites,cap)
                    self.assertTrue(np.isinf(r) or linked(d,5,r,sites,cap))
                    self.assertFalse(linked(d,5,r-1 if r<6 else 5,sites,cap))
                self.assertEqual(need(options,sites,4),need(options,sites,8))

    def test_work(self):
        d = np.array([[1],[3],[3],[3]],dtype=float)
        self.assertAlmostEqual(workload(d,5),1.5)
        self.assertTrue(np.isinf(workload(d,2)))
        self.assertEqual(workload(np.zeros((4,1)),2),0)

    def test_chain(self):
        d = np.array([[1,9,9],[4,1,9],[9,4,1],[9,9,4]],dtype=float)
        o = choices(d,5)
        self.assertEqual(need(o,15,2),4)
        self.assertEqual(need(o,15,4),1)
        self.assertEqual(need(o,6,4),4)
        self.assertTrue(np.isinf(need(o,2,8)))
        self.assertAlmostEqual(workload(d,5),1.6)
