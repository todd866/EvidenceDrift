from unittest import TestCase
import numpy as np
from ratewidth import compatible, factors


class Check(TestCase):
    def test_controls(self):
        for method, pair in factors(483).items():
            self.assertEqual(bool(compatible((7.9,7.3,8.7),pair)), method != 'Wald')
        for pair in factors(450).values():
            self.assertTrue(compatible((12.6,11.5,13.8),pair))

    def test_first_matches(self):
        k = np.arange(1,6001)
        for method, pair in factors(k).items():
            matches = k[compatible((16.4,15.9,16.9),pair)]
            self.assertEqual(matches.min(), {'Wald':3416,'log':3414,'Garwood':3443}[method])

    def test_one_event_garwood(self):
        a,b = factors(1)['Garwood']
        self.assertAlmostEqual(a, -np.log(.975))
        self.assertAlmostEqual((1+b)*np.exp(-b), .025)
