import os
import unittest
from voyages import np, read, ceiling, certificate, split_checks


class Sharing(unittest.TestCase):
    def test_exact_profiles(self):
        # Target is 20% each of two disjoint profiles plus a disjoint remainder.
        f = np.array([[.6,.6,1.8],[3,0,0],[0,3,0]])
        g = f@f.T/3
        self.assertAlmostEqual(ceiling(g,0,[1,2],0)[0],.4)
        self.assertAlmostEqual(ceiling(g,1,[0],0)[0],.6/g[0,0])

    def test_repeated_contact(self):
        incoming = np.array([.01,.03,.02,.02])
        current = np.zeros(4)
        for _ in range(20):
            current = .95*current+.05*incoming
        np.testing.assert_allclose(current,(1-.95**20)*incoming)
        np.testing.assert_allclose(current/current.mean(),incoming/incoming.mean())

    def test_aggregate_checks(self):
        matrices = dict(read(os.environ["SHARING"]))
        for name,cap,split in [("Denisovan",.127,.145),("Neanderthal",.63,.683)]:
            g = matrices[name]
            opt,d = ceiling(g,0,list(range(1,16)))
            num,den,_ = certificate(g,d)
            self.assertTrue(opt-1e-8 <= num/den < cap)
            self.assertLess(num/den-opt,.00001)
            s = list(split_checks(g))
            self.assertEqual(len(s),1000)
            self.assertLess(max(s),split)
