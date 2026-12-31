import unittest
from itertools import product

from nei import DATA, Matrix, candidates, compatible, fitted_ci, joint, pooled, reconstructions


class TestNEI(unittest.TestCase):
    def test_two_partitions(self):
        self.assertEqual(compatible("blunt"),[Matrix(302,415,110,1134)])
        self.assertEqual(compatible("penetrating"),[Matrix(261,238,5,11)])
        self.assertEqual(joint(),Matrix(563,653,115,1145))
        self.assertEqual(compatible("older"),[Matrix(66,67,38,412)])
        self.assertFalse(compatible("black"))
        self.assertFalse(compatible("other"))

    def test_reversal_independent_of_subgroup_choice(self):
        self.assertEqual(len(compatible("overall")),3)
        for opt in compatible("overall"):
            base=list(candidates(2476,DATA[0][2],opt.events))
            universal=list(candidates(2476,DATA[-1][2],opt.events))
            self.assertTrue(base and universal)
            for b,u in product(base,universal):
                self.assertLess(b.fn,u.fn)
                self.assertGreater(b.calls,u.calls)
                self.assertLess(u.cost(),b.cost())
                if opt.events==678:
                    self.assertTrue(197<=b.fn<=198 and 200<=u.fn<=201)

    def test_site_constraints(self):
        self.assertEqual(sum(r[1] for r in DATA[1:6]),2576)
        pairs=list(reconstructions())
        self.assertEqual(len(pairs),2)
        for p in pairs:
            self.assertEqual(sum(p[0][0]),1648)
            base,model=(pooled(*v) for v in zip(*p))
            self.assertEqual(model,joint())
            self.assertIn(base.fn,[197,198])
            self.assertIn(base.cost()-model.cost(),(164,167))
            b,m=(pooled(*v) for v in zip(*p[1:]))
            self.assertEqual((b.fn,b.fp,m.fn,m.fp),(43,80,37,126))
            self.assertEqual(m.cost()-b.cost(),22)
            self.assertLess(m.cost(8),b.cost(8))

    def test_interval_diagnostic(self):
        try:
            import scipy
        except ImportError:
            self.skipTest("exact binomial interval cross-check uses SciPy")
        for p in reconstructions():
            failures=[(row[0],i,j) for pair,row in zip(p,DATA[1:6],strict=True)
                      for i,(m,stats) in enumerate(zip(pair,row[2:],strict=True))
                      for j,ok in enumerate(fitted_ci(m,stats)) if not ok]
            self.assertEqual(failures,[("KY",0,3)])
        for row,expected in [(DATA[0][2],2),(DATA[-1][2],1),(DATA[0][3],1)]:
            self.assertEqual(sum(all(fitted_ci(m,row)) for m in candidates(2476,row,678)),expected)
