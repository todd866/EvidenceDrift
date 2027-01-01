import unittest
from diverflow import schedules, history, solve
from islandwork import crew


class Flow(unittest.TestCase):
    def test_island_limit(self):
        for f in (.1, .25, .5):
            for h in (0, 1):
                self.assertEqual(history(.24, [0]*45, .4, 1, f=f, inherit=h)[:3],
                                 crew(.24, f, .4, h))

    def test_neutral_accounting(self):
        for m in (.0025, .01, .02):
            for access in (0, .5, 1):
                for name, rates in schedules(m).items():
                    expected = .24 if name == 'none' else .07+(.24-.07)*(1-m)**45
                    p,d,o,_ = history(.24, rates, 0, access)
                    if access == 1 or name != 'steady':
                        self.assertAlmostEqual(p, expected)
                    else:
                        self.assertGreater(p, expected)
                    self.assertAlmostEqual(p, .1*d+.9*o)

    def test_switch(self):
        start = .235619
        grid = schedules()
        s,p,d,o,h = solve(start, grid['steady'], 0, 3)
        q,e,u,k = history(start, grid['late'], s, 0)
        self.assertAlmostEqual(h, .33)
        self.assertTrue(p > q and h < k)
        for freq, pin in zip((d,o,e,u), (357969,302031,394752,275833)):
            self.assertLess(abs(freq*1e6-pin), 1)
        for access, lag in [(1,0), (0,1)]:
            pulse = [0]*45
            pulse[44-lag] = grid['late'][-1]
            self.assertLess(history(start,pulse,s,access)[3],
                            history(start,grid['steady'],s,access)[3])

    def test_capacity(self):
        with self.assertRaises(ValueError):
            history(.24, [.95], .4, 0)
