from itertools import product
import unittest
import numpy as np
from mothersahul import transition, survive, renewal, lines, P


class MaternalTests(unittest.TestCase):
    def test_exact(self):
        for n in range(1,6):
            row = transition(n)
            for k in range(n+1):
                counts = np.bincount([len(set(x)) for x in product(range(n),repeat=k)],minlength=n+1)
                np.testing.assert_allclose(row[k],counts/n**k)

    def test_exchange(self):
        # Forward paths for 3 slots, 1 later immigrant, one step on either side.
        counts = np.zeros((4,2))
        for first in product(range(3),repeat=3):
            mixed = first[:2]+(3,)
            for last in product(range(3),repeat=3):
                ancestors = {mixed[i] for i in last}
                counts[len(ancestors-{3}),int(3 in ancestors)] += 1
        np.testing.assert_allclose(counts/3**6,renewal(3,1,1,1))

    def test_limits(self):
        np.testing.assert_allclose(renewal(65,0)[:,0],survive(65,10))
        np.testing.assert_allclose(renewal(65,65)[0],survive(65,5))
        for i in (0,5,10,20,30,65):
            joint = renewal(65,i)
            self.assertAlmostEqual(joint.sum(),1)
            self.assertAlmostEqual((joint*np.arange(i+1)).sum(),survive(65,5)@np.arange(66)*i/65)

    def test_topology(self):
        low = dict.fromkeys(P+('S','O',"M15'16"),40)
        low.update(P=60,N=65,M=65,P8=53,P11=56,S=51)
        self.assertEqual(lines(50,low)[:4],(13,8,3,2))
        self.assertEqual(lines(50,low,False)[0],10)
        self.assertEqual(lines(53,low)[0],11)
        with self.assertRaises(ValueError):
            lines(65,low)
