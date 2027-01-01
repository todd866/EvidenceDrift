import unittest
from datetime import date
from windweek import project,pick,compare,DAY

class Wind(unittest.TestCase):
    def test_components(self):
        self.assertEqual(project(3,4,'N'),4)
        self.assertEqual(project(3,4,'S'),-4)
        self.assertAlmostEqual(project(1,-1,'SE'),2**.5)
    def test_cue(self):
        self.assertEqual(pick([-1,1,-1]),1)
        self.assertEqual(pick([0,0,-1]),2)
        self.assertEqual(pick([1,0,1]),0)
    def test_year_boundaries_and_placebo(self):
        start=date(1999,12,31)
        w={start+i*DAY:0 for i in range(740)}
        w[start]=1
        w[date(2000,1,1)]=6
        w[date(2001,1,1)]=2
        w[date(2001,1,3)]=8
        a,b=compare(w,[2000,2001],1,1,2,2)
        self.assertEqual((a[4],a[6],a[7]),(3,0,0))
        self.assertEqual((b[4],b[6],b[7]),(4,1,1))
        # December 31 includes the following January 1 in its two-day mean.
        self.assertAlmostEqual(a[0],(3+1)/366)
