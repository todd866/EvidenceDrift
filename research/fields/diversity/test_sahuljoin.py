from itertools import product
import unittest
import numpy as np
from sahuljoin import from_coast, count_dates
from sahultransfer import coast_distance,routes


class Join(unittest.TestCase):
    def test_reverse(self):
        shore=np.zeros((6,7),bool)
        shore[1:4,2]=True
        shore[4,4]=True
        wet=~shore
        landings=np.zeros_like(wet)
        landings[2,2]=landings[4,4]=True
        s=(.7,.5)
        backward=from_coast(wet,s,landings)
        for i,j in np.argwhere(wet):
            start=np.zeros_like(wet)
            start[i,j]=True
            forward=coast_distance(routes(wet,s,start,np.zeros(wet.shape)),s)
            self.assertAlmostEqual(backward[i,j],forward[landings].min())

    def test_exhaustive(self):
        for row in product((0,21,60,61),repeat=6):
            a,b=np.array(row).reshape(2,3)
            split,joined,counts=count_dates(a,b,20,45)
            expected=[]
            for first in range(1,5):
                expected.append(sum(any(first+3<=second and x<=(second-first-3)*20 and y<=45
                                        for second in range(1,8)) for x,y in zip(a,b)))
            self.assertEqual(expected,counts)
            self.assertEqual(joined,4*sum(n>0 for n in expected))
            self.assertLessEqual(joined,split)

    def test_incompatible(self):
        a,b=np.array([[20,80],[80,20]])
        self.assertEqual(count_dates(a,b,20,30)[:2],(12,0))

    def test_radius(self):
        from sahuljoin import robust
        field=np.ones((7,7),bool)
        field[0,0]=False
        valid=np.ones(48,bool)
        valid[23]=False
        loc=np.argwhere(field)
        bad=np.vstack((loc[~valid],np.argwhere(~field)))
        for r in (0,1,1.5,2):
            expected=0
            for i,j in loc:
                if min(i+1,7-i,2*(j+1),2*(7-j))<=r:
                    continue
                expected+=int(np.min(np.hypot(bad[:,0]-i,2*(bad[:,1]-j)))>r)
            self.assertEqual(robust(field,valid,(1,2),r),expected)

    def test_calendar_output(self):
        from pathlib import Path
        text=Path(__file__).with_name('sahuljoin.txt').read_text()
        self.assertEqual(text.count('arcsec level radius wet_cells'),8)
        rows=[s.split() for s in text.splitlines() if s[0].isdigit()]
        self.assertEqual(len(rows),148)
        for row in rows:
            split,joined,c1,c2,c3,c4,incoming,r1,r2=map(int,row[3:])
            self.assertLessEqual(joined,split)
            self.assertEqual(joined,4*sum(n>0 for n in (c1,c2,c3,c4)))
            self.assertTrue(min(int(row[1]),incoming)>=c1>=c2>=c3>=c4)
            self.assertTrue(c1>=r1>=r2)
