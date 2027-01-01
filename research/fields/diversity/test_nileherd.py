import os
import unittest
from nileherd import PN,E,L,D,M,Path,read,counts,joint,classify,errors


class Audit(unittest.TestCase):
    def test_population(self):
        data=read(Path(os.environ['NILE_DIR']))
        pn=[r for r in data if r[0] in PN]
        self.assertEqual(counts(pn),(28,24,19,20,13,0,7,15))
        self.assertEqual(counts(data),(46,41,32,34,25,9,8,27))
        self.assertEqual(len(joint(pn)),7)
        for c,a,b,d,ratio,rho in joint(pn):
            self.assertLess(145*c*c,a*a+b*b)
            self.assertGreater(ratio,17)
            self.assertAlmostEqual(d*d+c*c,2*(a*a+b*b))

    def test_different_partners(self):
        rows={frozenset(k):(.3,{}) for k in [(E,M),(L,D),(E,L,D)]}
        self.assertEqual(classify(rows),(True,True,True,False,False,True))
        self.assertFalse(any(classify(rows,cut=.3)))

    def test_independent(self):
        c,a,b,d,ratio,rho=errors({E:(.3,.03),L:(.3,.04),D:(.4,.05)})
        self.assertEqual((c,d,ratio,rho),(5,5,1,0))
