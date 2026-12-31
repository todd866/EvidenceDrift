import unittest
from fractions import Fraction as Q
from yster import PROBS, span, coverage


class Windows(unittest.TestCase):
    def test_scale(self):
        ages = {0: ("a", Q(100), dict.fromkeys(PROBS, Q(100))),
                100: ("b", Q(2100), dict.fromkeys(PROBS, Q(2100)))}
        self.assertEqual(span(ages,0,100), (2000,Q(1,2),2000,Q(1,2)))
        self.assertEqual(coverage(ages,0,100,Q(1,2)), (2000,0,0))
        self.assertEqual(coverage(ages,0,100,Q(1,4)), (4000,Q(1,2),Q(19,20)))

    def test_common_draws(self):
        # Exhaustive empirical distribution, no endpoint independence.
        top = list(range(40))
        for base in (list(range(40,80)), list(range(79,39,-1))):
            def row(v):
                return ("", Q(sum(v),40), {p: sorted(v)[int(p*40)-1] for p in PROBS})
            ages = {0:row(top),1:row(base)}
            for limit in range(1,90):
                _,m,q = coverage(ages,0,1,Q(10,limit))
                actual = Q(sum(b-t < limit for t,b in zip(top,base)),40)
                self.assertLessEqual(max(m,q),actual)
