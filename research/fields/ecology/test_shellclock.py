from unittest import TestCase
from shellclock import predict,corrections,changes,pin,erase_trips
from shoreseason import allocations
from seasons import total


class ShellClock(TestCase):
    def test_edges(self):
        self.assertEqual(predict(-7,'warming',False),'spring')
        self.assertEqual(predict(-35,'cooling',False),'autumn')
        self.assertEqual(predict(-35,'cooling',True),'summer')
        self.assertEqual(predict(64,'cooling',False),'winter')

    def test_moves(self):
        for n,r in corrections((3,3,4,2)):
            self.assertEqual(sum(r),12)
            self.assertEqual(n,r[1]-3+2-r[3])
            self.assertGreaterEqual(sum(x>0 for x in r),3)
        self.assertNotIn((2,(0,1,0,0)),list(corrections((0,0,0,1))))

    def test_joint(self):
        for tr,expected in [(0,11),(2,8)]:
            v = changes(pin((2,1,8,0),(7,3,3,9),(5,2,3,7),tr))
            self.assertEqual(min(i for i,a,w,*_ in v if a<=0 and w<=0),expected)

    def test_trip_limit(self):
        x,y = ((1,1,4,0),(1,0,4,0)),((5,2,3,7),(2,1,0,2))
        for tr in (0,2):
            cases = [(total(*a),total(*b)) for a,b in allocations(x,y,tr)]
            for season in (2,3):
                direct = min(v[0] for v in changes(cases) if v[season-1]<=0)
                self.assertEqual(direct,erase_trips(x,y,tr,1,season))
        self.assertEqual(erase_trips(x,y,0,99,3),9)
