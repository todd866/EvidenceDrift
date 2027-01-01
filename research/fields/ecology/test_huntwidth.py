import unittest
from itertools import permutations
import pandas as pd
import numpy as np
from huntwidth import cohort, channels, metrics, fit


class Hunts(unittest.TestCase):
    def test_local_keys_and_thresholds(self):
        def site(n):
            return pd.DataFrame(dict(group_type='Independent',
                                     forager_id=np.repeat(range(n), 7),
                                     harvest=([1]*6+[0])*n))
        weak = site(7)
        weak.loc[0, 'harvest'] = 0
        self.assertEqual([len(x) for x in cohort([weak, site(6), site(7), site(7)])],
                         [49, 49])

    def test_finite_null(self):
        rows = [metrics(pd.DataFrame(dict(forager_id=[0,0,1,1,1], y=y)))
                for y in permutations([0,1,2,3,7])]
        self.assertAlmostEqual(np.mean([r[2] for r in rows]), rows[0][3])

    def test_interaction(self):
        t = pd.DataFrame(dict(forager_id=[0,0,1,1,1,2,2], y=[0,6,0,0,9,1,2]))
        t['hit'] = t.y > 0
        parts = channels(t)
        self.assertLess(parts[2], 0)
        self.assertAlmostEqual(parts.sum(), metrics(t)[2])
        self.assertAlmostEqual(channels(t[t.hit])[1], metrics(t[t.hit])[2])

    def test_slope(self):
        for weight in (False, True):
            raw, excess = fit([(12,1,.2,.1),(30,2,.4,.3)], weight)
            self.assertAlmostEqual(raw,.2)
            self.assertAlmostEqual(excess,0)
