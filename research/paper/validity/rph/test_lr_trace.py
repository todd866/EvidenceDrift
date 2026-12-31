import unittest
from lr_trace import ratios,COUNTS,matching
from spot_review import select


class TestTrace(unittest.TestCase):
    def test_source_counts(self):
        self.assertEqual(tuple(sum(v[i] for v in list(COUNTS.values())[1:])+extra
                         for i,extra in enumerate((52,7,1))),COUNTS['Any anticoagulant'])
        self.assertEqual(tuple(a+b for a,b in zip(COUNTS['Any anticoagulant'],(713,65,16))),
                         (1147,112,22))

    def test_directions(self):
        for n in (49,88):
            self.assertLess(ratios(n,2,112)[0][0],1)
            q,l,u=ratios(n,2,22)[0]
            self.assertTrue(l<1<q<u)

    def test_recover(self):
        target={(n,'Composite b'):((x,),(y,)) for n,(x,y) in zip(list(COUNTS)[1:],
                [(0,1.04),(.05,1.23),(.39,1.03),(.21,1.07)])}
        self.assertEqual([e for e in range(2,945) if matching(target,e)],[112,113])

    def test_selection(self):
        data=[dict(id=str(n),finding='yes' if n else None) for n in range(48)]
        self.assertEqual(select(data),select(reversed(data)))
        self.assertNotIn('0',select(data))
