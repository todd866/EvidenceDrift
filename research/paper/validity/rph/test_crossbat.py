import unittest
from itertools import combinations
from crossbat import bounds, pool, rows, summary, expected


class Crossbat(unittest.TestCase):
    def test_overlap(self):
        for n in range(7):
            for a in range(n+1):
                for b in range(n+1):
                    sizes = [len(set(x)&set(y)) for x in combinations(range(n),a)
                             for y in combinations(range(n),b)]
                    self.assertEqual(bounds(n,a,b),(min(sizes),max(sizes)))
        self.assertEqual(bounds(80,72,40),(32,40))
        self.assertEqual(bounds(80,69,37),(26,37))
        with self.assertRaises(ValueError):
            bounds(80,81,1)

    def test_replay(self):
        for i in range(3):
            with self.assertRaises(ValueError):
                pool(rows(i))
            self.assertEqual(summary(pool(rows(i),replay=True)),expected[i])


class Events(unittest.TestCase):
    def test_published_plots(self):
        from crossbat_events import fig10, fig16, mh
        for data, expected_row in [(fig10,(3.09,1.58,6.01,10.96,.32)),
                                   (fig16,(8.40,1.57,45.06,5.99,1.41))]:
            rr,lo,hi,q,tau=mh(data)
            for x,y in zip((rr,lo,hi,q,tau),expected_row):
                self.assertLess(abs(x-y),.0051)
            inv=mh([(b,m,a,n) for a,n,b,m in data])
            for x,y in zip((rr,lo,hi), (inv[0],inv[2],inv[1])):
                self.assertAlmostEqual(x,1/y,delta=.003*x)
        with self.assertRaises(ValueError):
            mh([(1,1,0,1),(0,2,0,2)])
