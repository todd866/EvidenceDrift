import math
import os
from unittest import TestCase
from safetytime import models, months, reverse, threat


class Safety(TestCase):
    def test_population(self):
        rows = threat(os.environ['REVIEW'])
        self.assertEqual(len(rows),12)
        self.assertEqual(sum(r[4]=='Female only' for r in rows),9)
        self.assertEqual(sum('Add Health' in r[1] for r in rows),3)

    def test_paper(self):
        estimates,t,counts = models(os.environ['STUDY'])
        self.assertEqual(estimates,[(2,.234,.0707,3606),(6,.194,.113,1555),(7,.146,.118,1504)])
        self.assertEqual(sum(counts),estimates[0][3])
        self.assertAlmostEqual(t,estimates[0][1]/estimates[0][2],delta=.01)

    def test_intervals(self):
        self.assertGreater(months(.234,.0707)[1],0)
        self.assertLess(months(.146,.118)[1],0)

    def test_bayes(self):
        # Construct the mixture first. Recover both group densities.
        p = 3181/3606
        sd = 1.3713
        def odds(y):
            f = math.exp(-.5*((y-11.85)/sd)**2)
            g = math.exp(-.5*((y-12.084)/sd)**2)
            mix = p*g+(1-p)*f
            q = p*g/mix
            self.assertAlmostEqual((1-q)*mix/(1-p),f)
            self.assertAlmostEqual(q*mix/p,g)
            return q/(1-q)
        for y in (10,12,14):
            self.assertAlmostEqual(odds(y+1)/odds(y),reverse(.234,sd))
