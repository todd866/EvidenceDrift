from itertools import permutations
from unittest import TestCase
from growth import F, synthetic, extreme, mean, median, stdev


class Growth(TestCase):
    def test_examples(self):
        (a,d),(b,e) = synthetic()
        self.assertEqual(a,b)
        self.assertEqual(list(map(len,a)),[5,15,13,4,9])
        self.assertEqual(list(map(median,a)),[16.5,12.4,7.1,10.6,18.5])
        self.assertAlmostEqual(mean(sum(a,[])),15.1)
        self.assertAlmostEqual(stdev(sum(a,[])),11.3)
        self.assertTrue(max(d)<0<min(e))
        self.assertGreater(max(a[2]),17)  # intentionally incompatible with plot

    def test_sort(self):
        v = [0,1,1,4,5,8]
        brute = [(F(p[0])+F(sum(p[1:3]),2)+F(sum(p[3:]),3))/3 for p in permutations(v)]
        self.assertEqual(extreme(v,[1,2,3],True),min(brute))
        self.assertEqual(extreme(v,[1,2,3],False),max(brute))
