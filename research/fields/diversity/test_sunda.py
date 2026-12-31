import unittest
from sunda import Q, factors, displaced


class Sunda(unittest.TestCase):
    def test_endpoints(self):
        for old, new, low in [((106491,14080),(63490,25205),40),
                              ((80285,6068),(63316,12635),21)]:
            loss, land, pop, proxy = factors(tuple(map(Q,old)),tuple(map(Q,new)))
            self.assertTrue(low < loss < low+1)
            self.assertEqual(proxy, Q(new[1],new[0])/Q(old[1],old[0]))
            self.assertEqual(land*pop,proxy)

    def test_access(self):
        for i in range(1,101):
            kept = Q(i,100)
            self.assertEqual(displaced(kept,4,Q(1,4)),1-kept)
            self.assertEqual(displaced(kept,4,0),0)
            self.assertEqual(displaced(kept,4,1),Q(4*(100-i),i+4*(100-i)))

    def test_learning(self):
        from sunda import transmission
        self.assertEqual(transmission(Q(1,2),1,0,10), Q(1,2))
        self.assertEqual(transmission(Q(1,2),0,1,1), Q(1,2))
        self.assertEqual(transmission(Q(1,2),1,1,2), Q(15,16))
