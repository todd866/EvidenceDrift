import unittest
from null_screen import scan


class TestScreen(unittest.TestCase):
    def test_direction(self):
        for s,label in [
            ("OR 2.6; 95% CI = 1.12 to 6.04, P = .96","excludes_null_high_p"),
            ("SMD = −0.9; 95% CI [−1.17, 0.63]; P < 0.00001","spans_null_low_p"),
            ("RR, 1.08, 95% CI = 0.99-1.17; P = 0. 083","aligned"),
            ("MD 1.3, 95% CI (0.5, 2), p = 0.05","boundary"),
            ("MD 1.3, 95% CI (0.5, 2), p < 0.10","indeterminate"),
            ("OR = -3.1, 95% CI = [-4.96, -1.25], P = 0.55","malformed_or_inverted"),
        ]:
            self.assertEqual(list(scan(s)),[(label,s.replace("−","-").replace("0. 083","0.083"))])
        for s in ("RR = 1.2, 95% CI 1.1-1.3; p=2e-4", "95% CI 15-20 p = .12",
                  "OR 2.6; 95% CI 1.12 to 6.04, heterogeneity P = .96"):
            self.assertEqual(list(scan(s)),[])


class TestLocking(unittest.TestCase):
    def test_plot(self):
        from locking import rows, odds, p_heterogeneity_3df
        rr,lo,hi,q,tau,p = odds(rows)
        self.assertEqual(tuple(round(x,2) for x in (rr,lo,hi,q,tau,p,p_heterogeneity_3df(q))),
                         (.55,.26,1.15,9.26,.38,.11,.03))
        inv = odds([(b,m,a,n) for a,n,b,m in rows])
        self.assertAlmostEqual(rr*inv[0],1)
        self.assertAlmostEqual(inv[-1],p)
        with self.assertRaises(ValueError):
            odds([(0,3,1,3),*rows])
