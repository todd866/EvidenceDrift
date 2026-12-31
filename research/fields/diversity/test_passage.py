import unittest
from fractions import Fraction as Q
import numpy as np
from passage import contrast, permitted, relocate, LABELS
from passage_check import trial, binomial


class Checks(unittest.TestCase):
    def test_policies(self):
        n = np.tile(np.array([[20, 21, 0, 9], [10, 10, 9, 0]]), (len(LABELS), 1, 1))
        allowed = permitted(n)
        self.assertFalse(allowed[0].any())
        self.assertTrue(allowed[1:4].all())
        for a in allowed[4:7]:
            np.testing.assert_array_equal(a, [[0, 1, 0, 1], [0, 0, 1, 0]])
        np.testing.assert_array_equal(allowed[-1], allowed[4, ::-1])

    def test_direction(self):
        class AllLeave:
            def binomial(self, n, p):
                return n.copy() if np.isscalar(p) else np.zeros_like(n)

        x = np.zeros((8, 2, 81, 1), int)
        x[:, 0, 5, 0] = 31
        x[:, 1, 30, 0] = 10
        original = x.copy()
        trips, lost = relocate(x, AllLeave())
        self.assertFalse(lost.any())
        np.testing.assert_array_equal(x.sum(1), original.sum(1))
        self.assertEqual(list(trips[:, 0]), [0, 41, 41, 41, 31, 31, 31, 10])
        self.assertEqual(x[4, 1, 5, 0], 31)

    def test_exact(self):
        for loss in [Q(0), Q(1, 20), Q(1)]:
            safe, regional, _ = trial(20, 6, loss, False)
            self.assertEqual(safe, binomial(20, 7, Q(1, 10)) * (1 - loss) ** 7)
            self.assertEqual(
                regional, 1 - sum(binomial(20, k, loss / 10) for k in [0, 1])
            )
            self.assertEqual(
                trial(20, 6, loss, True)[0], binomial(20, 7, Q(1, 10)) * (1 - loss)
            )

    def test_matched(self):
        class FatalTrip:
            def binomial(self, n, p):
                if np.isscalar(p):
                    assert p == 0.05
                    return n.copy()
                np.testing.assert_array_equal(p[:, :, 0, 0], [[0.0045]*2, [0.1, 0]])
                return n * (p > 0)

        x = np.array([21, 10] * 2).reshape(2, 2, 1, 1)
        trips, lost = contrast(x, FatalTrip())
        np.testing.assert_array_equal(trips, lost)
        np.testing.assert_array_equal(x.reshape(-1), [0, 0, 0, 10])
