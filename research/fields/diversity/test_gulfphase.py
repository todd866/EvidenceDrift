import unittest
import numpy as np
from gulfphase import M, X, check, step, distance, phase, stationary, transition


class Calendar(unittest.TestCase):
    def test_all(self):
        counts = check()
        self.assertEqual(list(counts),[3,1,0,0,0,0,1,3,5,6,5])
        for who in range(4):
            for target in range(M):
                before = phase(X)
                after = phase(step(X,target,who))
                np.testing.assert_array_equal(distance(after-target),
                                              np.maximum(0,distance(before-target)-1))
                for r in range(M):
                    part = step(X[before==r],target,who)
                    self.assertEqual(len(np.unique(part,axis=0)),M**3)

    def test_distribution(self):
        T = transition(9,.5,.1)
        prob = np.eye(M)[2] @ np.linalg.matrix_power(T,400)
        np.testing.assert_allclose(prob,stationary(T))
        self.assertAlmostEqual(prob[9],.60911,places=5)
        np.testing.assert_allclose(stationary(transition(9,0,.1)),np.ones(M)/M)
