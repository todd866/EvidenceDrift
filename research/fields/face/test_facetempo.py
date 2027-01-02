from unittest import TestCase
from facetempo import Q, progress, envelope, fit


class TestTempo(TestCase):
    def test_exact_common_fraction(self):
        rows = {'one': (2,4,8), 'two': (8,11,17)}
        self.assertEqual(fit({k:tuple(map(Q,v)) for k,v in rows.items()}), Q(1,3))

    def test_holdout(self):
        rows = {'one': (Q(0),Q(1),Q(2)), 'two': (Q(1),Q(1),Q(3))}
        self.assertEqual(fit(rows,'two'), Q(1,2))
        self.assertEqual(fit(rows), Q(1,4))

    def test_overshoot(self):
        lo,hi = envelope(Q('96.6'),Q('100.2'),Q('99.9'))
        self.assertGreater(lo,1)
        self.assertEqual(hi,Q(9,8))

    def test_separation(self):
        def limits(s):
            return envelope(*map(Q,s.split()))
        self.assertGreater(limits('93.5 98.6 100.1')[0],limits('83.1 93 99.8')[1])
        self.assertGreater(limits('88.4 98.3 99.7')[0],limits('90.2 95.1 97.8')[1])
        self.assertEqual(progress(Q(831),Q(930),Q(998)),Q(99,167))
