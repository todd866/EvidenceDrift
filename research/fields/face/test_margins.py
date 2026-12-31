from itertools import product
import unittest
import numpy as np
from margins import margins, alternative, movable, bound, radial


class Margins(unittest.TestCase):
    def test_enumerate(self):
        xy = np.array(list(product(range(2), range(3))))
        a = margins(xy)
        w = np.array([0.1, 0.2, 0.0, 0.7, 0.3, 0.2])
        all_edits = np.array(list(product([0.0, 1.0], repeat=6)))
        for m in all_edits[1:]:
            pool = all_edits[np.all((a @ all_edits.T).T == a @ m, axis=1)]
            values = pool @ w
            np.testing.assert_allclose(
                bound(a, m, w), [values.min(), values.max()], atol=1e-9
            )
            self.assertEqual(alternative(a, m), len(pool) > 1)
            self.assertAlmostEqual(
                movable(a, m), np.abs(pool - m).sum(1).max() / (2 * m.sum())
            )

    def test_partial(self):
        xy = np.array(list(product(range(2), repeat=2)))
        a = margins(xy)
        for m, v in [
            (np.array([0.4, 0.0, 0.0, 1.0]), 0.8 / 1.4),
            (np.array([0.4, 1.0, 1.0, 0.0]), 1.2 / 2.4),
            (np.array([0.4, 1.0, 0.0, 0.0]), 0.0),
        ]:
            self.assertAlmostEqual(movable(a, m), v)
            self.assertEqual(alternative(a, m), v > 0)

    def test_centre_ties(self):
        xy = np.array(list(product(range(3), repeat=2)))
        x = radial(xy, (1, 1))
        self.assertAlmostEqual(x.sum(), 1.8)
        self.assertAlmostEqual(x[4], 1)
        np.testing.assert_allclose(x[[1, 3, 5, 7]], 0.2)
