from itertools import combinations_with_replacement
import unittest
import numpy as np
from margin import audit


class Window(unittest.TestCase):
    def test_exhaustive(self):
        for v in combinations_with_replacement(range(-4,5),5):
            for t in (1,2):
                best=min(sum(abs(i-u)>t for i in v) for u in range(-4,5))
                got=audit(np.array(v)[:,None],t)
                self.assertEqual(got,(int(min(v)<=-t and max(v)>=t),0,int(best>0),best,5))

    def test_closed_boundaries(self):
        d=np.array([[-5,1,-6]]*5+[[5,12,6]]*5)
        self.assertEqual(audit(d,5),(2,2,2,10,30))
        self.assertEqual(audit(-d[::-1],5),audit(d,5))

    def test_invalid(self):
        for d in ([[1.5]],[],[[1000001]],[[float('nan')]]):
            with self.assertRaises(ValueError):
                audit(d,5)
