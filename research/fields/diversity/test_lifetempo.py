from itertools import product
from unittest import TestCase
from lifetempo import F, RATES, bounds


class TestGradient(TestCase):
    def test_scale_reversal(self):
        for a,b,x,y in product([F(745,100),F(755,100)], [F(1555,100),F(1565,100)],
                               [F(51,2),F(53,2)], [F(9,2),F(11,2)]):
            self.assertGreater(b-a, b/y-a/x)
            self.assertLess(b/a, (b/y)/(a/x))

    def test_absolute_gap_peaks_in_thirties_among_three(self):
        intervals = []
        for v,q in zip(RATES,[26,12,5]):
            low,high = bounds(v,q)
            intervals.append((v-F(1,20)-high, v+F(1,20)-low))
        self.assertGreater(intervals[1][0], max(intervals[0][1], intervals[2][1]))

    def test_reported_ratios(self):
        self.assertEqual((RATES[2]/5)/(RATES[0]/26), F('10.816'))
