from unittest import TestCase
from shorestatus import history,mix,select,average,fit,error
from math import exp

class Shore(TestCase):
    def test_odds(self):
        for p in (0,.5,1):
            self.assertAlmostEqual(select(p,0),p)
        self.assertAlmostEqual(select(.5,.2),1/(1+exp(-.2)))
        self.assertAlmostEqual(history(m=0,social=0)[-1][0][2],1/(1+exp(-1.08)))
    def test_exchange(self):
        for m in (0,.01,.1):
            self.assertAlmostEqual(sum(mix((.1,.2,.9),m)),1.2)
        self.assertAlmostEqual(average((.1,.2,.9),0),.9)
    def test_split_with_feedback(self):
        base=history(access=.5,feedback=1,rate=1)
        for part in (0,.25,.5,.75):
            alt=history(access=.5,feedback=1,rate=1,social=part,direct=.0108*(1-part))
            self.assertLess(max(map(error,base,alt)),1e-12)
    def test_match(self):
        base=history()
        for w in (.05,1):
            cost,trial=fit(base,w)
            self.assertAlmostEqual(average(base[-1][0],w),average(trial[-1][0],w),10)
            self.assertGreater(max(map(error,base,trial)),.03)
