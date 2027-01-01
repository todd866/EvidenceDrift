import unittest
from foodroute import compatible, route


class Access(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(compatible(284,239),[])
        self.assertEqual(compatible(284,240),[])
        self.assertEqual(compatible(259,239),[62])
        self.assertEqual(compatible(125,8),[1])

    def test_track_paths(self):
        for a in range(6):
            for b in range(7):
                paths = ['MS']*a + ['MM']*(5-a) + ['SM']*b + ['SS']*(6-b)
                end = sum(p[1]=='S' for p in paths)
                if 0 < end < 11:
                    self.assertEqual(route(5,6,a,b),
                        (sum(p[0]!=p[1] for p in paths),end-6,end,
                         paths.count('MS')/end,paths.count('SM')/(11-end)))
