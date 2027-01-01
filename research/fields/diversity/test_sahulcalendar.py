from datetime import date,timedelta
from itertools import product,combinations
from pathlib import Path
import os
import unittest
from sahulcalendar import bounds,calendar,earliest


class CalendarTests(unittest.TestCase):
    def test_schedule(self):
        sites=calendar(Path(os.environ['SAHUL_TABLE']))
        chain=[sites[k] for k in (4,6,8)]
        self.assertEqual(list(map(lambda x:len(x[0]),chain)),[56,49,105])
        for lag,target in enumerate((16,12,8,4,0)):
            self.assertEqual(sum(earliest(chain,s,lag)[1].year==s.year
                                 for s in chain[0][0]),target)
        self.assertEqual(earliest(chain,date(1995,3,4),0)[1],date(1995,9,3))

    def test_exhaustive(self):
        d=date(1995,3,1)
        options=list(combinations([d+timedelta(days=i) for i in range(6)],2))
        for a,b in product(options,repeat=2):
            for lag in (0,1,2):
                valid=[y+timedelta(days=2) for x,y in product(a,b)
                       if y>=x+timedelta(days=1+lag)]
                plan=earliest([(a,1),(b,2)],d,lag)
                self.assertEqual(plan and plan[1],min(valid,default=None))

    def test_intersection(self):
        for eligible in range(11):
            for total in range(11):
                lo,hi=bounds(10,eligible,total*100)
                possible={sum(x<eligible for x in hits)/10
                          for hits in combinations(range(10),total)}
                self.assertLessEqual(lo,min(possible))
                self.assertGreaterEqual(hi,max(possible))
                self.assertLessEqual(hi-max(possible),.000501)
                self.assertLessEqual(min(possible)-lo,.000501)
