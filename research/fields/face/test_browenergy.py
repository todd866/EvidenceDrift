import unittest
from itertools import combinations
import numpy as np
from browenergy import choose, SPACING, CORNERS, stiffness, brick


class Energy(unittest.TestCase):
    def test_choice(self):
        scores = np.array([5, 12, 8, 7, 7])
        ok = np.array([True, False, True, True, True])
        p = choose(scores, ok, 2)
        self.assertEqual(list(p), [2, 3])
        self.assertEqual(
            scores[p].sum(),
            max(sum(scores[i] for i in q) for q in combinations(np.flatnonzero(ok), 2)),
        )

    def test_difference(self):
        cells = np.array([[0, 0, 0], [1, 0, 0]])
        nodes, order = np.unique(
            (cells[:, None, :] + CORNERS).reshape(-1, 3), axis=0, return_inverse=True
        )
        elements = order.reshape(-1, 8)
        K, dofs = stiffness(elements, SPACING)
        B, _ = stiffness(elements[:1], SPACING)
        B.resize(K.shape)
        free = np.repeat(nodes[:, 0] > 0, 3)
        f = np.zeros(len(free))
        f[1::3] = (nodes[:, 0] == 2) / 4

        def disp(t):
            u = np.zeros_like(f)
            u[free] = np.linalg.solve((K + B * t).toarray()[free, :][:, free], f[free])
            return u

        u = disp(0)
        e = u[dofs[0]]
        slope = e @ brick(SPACING) @ e
        eps = 1e-5
        self.assertAlmostEqual(
            slope, f @ (disp(-eps) - disp(eps)) / (2 * eps), places=6
        )
        drop = f @ (u - disp(0.2))
        self.assertTrue(slope / 6 <= drop <= slope / 5)
