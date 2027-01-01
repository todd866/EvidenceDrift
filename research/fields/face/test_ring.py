import unittest
import numpy as np
from ring import variance

class RepeatedOpponents(unittest.TestCase):
    def test_overlap(self):
        rng=np.random.default_rng(16)
        for size in (2,5,12):
            pairs=np.array([rng.choice(size,2,replace=False) for _ in range(40)])
            u=rng.normal(size=len(pairs))
            want=sum(u[i]*u[j] for i,x in enumerate(pairs) for j,y in enumerate(pairs)
                     if set(x)&set(y))
            self.assertAlmostEqual(variance(*pairs.T,u),want)
            pairs[::2]=pairs[::2,::-1]
            self.assertAlmostEqual(variance(*pairs.T,u),want)
