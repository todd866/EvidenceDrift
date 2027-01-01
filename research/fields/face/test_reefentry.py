import os
from pathlib import Path
import unittest
from reefentry import run, turnover, threshold, contrast
from diverflow import schedules, history
from islandwork import child


class Entry(unittest.TestCase):
    def test_records(self):
        root = Path(os.environ['REEF_DATA'])
        h,k = ((root/name).read_text() for name in ('h','k'))
        for term in ('27명 중 25명이 법환해녀학교', '115명으로 이 중 94명', '2~3개월','1~2년간'):
            self.assertTrue(term in h,term)
        for term in ('156명','30.1%(47명)'):
            self.assertTrue(term in k,term)

    def test_previous_limit(self):
        for rates in schedules().values():
            for a in (0,.5,1):
                for x,y in zip(run(.23,rates,.6,a,0),history(.23,rates,.6,a)):
                    self.assertAlmostEqual(x,y)

    def test_random_departures(self):
        d,o,g = child(.4,.6),child(.1,.2),child(.07,.07)
        for a in (0,.1,1):
            for m in (.01,.37,.6):
                x,y = turnover(d,o,g,m,a,1)
                for i in range(3):
                    self.assertAlmostEqual(.1*x[i]+.9*y[i],
                        (1-m)*(.1*d[i]+.9*o[i])+m*g[i])

    def test_crossings(self):
        for v,lo,hi in [(0,.212,.213),(1,.095,.096)]:
            p,s = .235619,.598316
            self.assertTrue(lo < threshold(p,s,v) < hi)
            for i in range(101):
                pop,_,_,survey = contrast(p,s,i/100,v)
                self.assertLess(pop,0)
                self.assertEqual(survey > 0, i/100 < lo)
