import unittest
from fractions import Fraction
from itertools import product
from selection import Arm, bounds, STAR


class Selection(unittest.TestCase):
    def test_witnesses(self):
        for monotone in (False, True):
            for mass, effect, w in bounds(*STAR, monotone):
                self.assertGreaterEqual(min(map(min,w)), 0)
                for arm, rows in zip(STAR, (w, zip(*w))):
                    self.assertEqual(list(map(sum,rows)),
                        [v*(330*331//arm.total) for v in
                         (arm.events,arm.selected-arm.events,arm.total-arm.selected)])
                self.assertEqual(mass, Fraction(sum(sum(r[:2]) for r in w[:2]),330*331))
                if monotone:
                    self.assertEqual(w[0][2]+w[1][2],0)

    def test_exhaustive(self):
        # Independent enumeration of paired potential states for four people.
        for mono in (False,True):
            found = {}
            for pairs in product(list(product(range(3),repeat=2)), repeat=4):
                if mono and any(x<2 and y==2 for x,y in pairs):
                    continue
                arms = tuple(Arm(4,4-z.count(2),z.count(0)) for z in zip(*pairs))
                if sum(a.selected for a in arms)<=4 and not mono:
                    continue
                both = [y-x for x,y in pairs if x<2 and y<2]
                if both:
                    found.setdefault(arms,set()).add(Fraction(sum(both),len(both)))
            for arms, effects in found.items():
                self.assertEqual([v for _,v,_ in bounds(*arms,mono)], [min(effects),max(effects)])

    def test_undefined(self):
        with self.assertRaises(ValueError):
            list(bounds(Arm(5,1,1),Arm(5,2,0)))
        with self.assertRaises(ValueError):
            list(bounds(*reversed(STAR),monotone=True))
        with self.assertRaises(ValueError):
            Arm(3,1,2)
