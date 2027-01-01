import unittest
from itertools import product
from ropewatch import Q, fits, gain, overlaps, worlds


class Cue(unittest.TestCase):
    def test_event_sets(self):
        for n in range(1,8):
            observed = {}
            for trial in product(range(4),repeat=n):
                d = sum(x&1 for x in trial)
                i = sum(x>>1 for x in trial)
                observed.setdefault((d,i),set()).add(trial.count(3))
            for (d,i),values in observed.items():
                self.assertEqual(values,set(overlaps(n,d,i)))

    def test_decisions(self):
        for far in [16,17]:
            for x,y in worlds(45,far):
                for n,d,h in [(120,45,x),(119,far,y)]:
                    for cost in [Q(1,4),Q(1,2),1,2,4]:
                        # True route diverted, false route remains open.
                        cases = [(True,True)]*d+[(True,False)]*h+[(False,False)]*(n-d-h)
                        def loss(policy):
                            return sum((cost if diverted else 1)
                                       for cue,diverted in cases if policy[cue]!=diverted)
                        base = min(loss([False,False]),loss([True,True]))
                        self.assertEqual(base-loss([False,True]),gain(n,d,h,cost))
                        self.assertEqual(base-min(loss(p) for p in product([0,1],repeat=2)),
                                         max(0,gain(n,d,h,cost)))

    def test_denominator(self):
        self.assertEqual(fits(Q('0.14226')),[(17,Q(239,2))])
