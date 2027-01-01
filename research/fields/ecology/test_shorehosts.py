from itertools import product
import unittest
import numpy as np
from shorehosts import outcomes, extensions, PAIRS


class Hosts(unittest.TestCase):
    def test_exhaustive(self):
        for bits in product([False,True],repeat=8):
            near = np.array(bits).reshape(4,2)
            d = np.where(near,5,6)
            def score(links, block=False):
                def available(i,j,x):
                    return (i!=j and near[j,x] and (i,j) in links
                            and (not block or i//2!=j//2))
                return np.array([sum(any(available(i,j,x) for j in range(4))
                                     for x in range(2) if near[i,x])/max(1,sum(near[i]))
                                 for i in range(4)])
            full = set(product(range(4),repeat=2))
            base = set(enumerate(PAIRS[0]))
            r = outcomes(d,5)
            np.testing.assert_equal(r[0],score(full))
            np.testing.assert_equal(r[5],score(full,True))
            for idx,p in enumerate(PAIRS):
                np.testing.assert_equal(r[idx+2],score(set(enumerate(p))))
            for (i,j),(gain,block) in zip(product([0,1],[2,3]),extensions(d,5)):
                links = base | {(i,j),(j,i)}
                self.assertEqual(gain,score(links).mean()-score(base).mean())
                self.assertEqual(block,score(links,True).mean())

    def test_exact_grid(self):
        local = 64*43*42+23*36*42+23*36*43
        cross = 21*43*42+21*36*42
        self.assertEqual((local-cross)*30994,19381*local)
