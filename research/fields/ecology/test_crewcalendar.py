from itertools import product
import unittest
from crewcalendar import audit, calendar, repeated, timing


class Calendar(unittest.TestCase):
    def test_independent_days(self):
        for n in range(7):
            p = .3
            expected = sum(p**sum(b)*(1-p)**(n-sum(b))
                           for b in product((0,1), repeat=n) if sum(b)>=2)
            self.assertAlmostEqual(repeated(n,p), expected)

    def test_extremes(self):
        for n in [0,21]:
            days,links = calendar(n)
            for x,y in links:
                paired = sum(any(x in c and y in c for c in day) for day in days)
                active = [set().union(*day) for day in days]
                self.assertEqual(paired,7)
                self.assertEqual(sum((x in d) != (y in d) for d in active), 2*n)

    def test_chronology(self):
        early,links = calendar(14,False)
        late,_ = calendar(14,True)
        self.assertEqual(audit(early),audit(late))
        self.assertEqual([set().union(*d) for d in early],[set().union(*d) for d in late])
        self.assertEqual(timing(early,links),timing(late[::-1],links))
