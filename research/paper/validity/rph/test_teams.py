import unittest
from itertools import product
from teams import F,limits,allocate,mean,REAL,SIM,exact_floor
from first_trigger import unique


class TeamAudit(unittest.TestCase):
    def test_cap(self):
        for total,cut in [(2477,F(67,89)),(2476,F(100,133))]:
            self.assertEqual(min(max(F(r,89),F(s,133)) for r,s,_,_ in limits(total)),cut)
            self.assertGreater(cut,F(3,4))

    def test_extremes(self):
        for high in [True,False]:
            for cap in [2,3,4]:
                sizes=(7,4,10,8)
                candidates=[mean(row,sizes) for row in product(range(cap+1),repeat=4) if sum(row)==6]
                self.assertEqual(mean(allocate(6,sizes,cap,high),sizes),
                                 (max if high else min)(candidates))

    def test_opposite(self):
        self.assertEqual((sum(REAL),sum(SIM)),(2477,1728))
        self.assertGreater(mean((67,22,0,0),REAL),mean((99,0,34,0),SIM))
        self.assertLess(mean((13,19,23,34),REAL),mean((46,16,39,32),SIM))
        self.assertEqual(exact_floor(),F(1,35))

    def test_mcc(self):
        self.assertEqual(unique(163,'6.7'),11)
        self.assertEqual(unique(463,'86.8'),402)
        with self.assertRaises(ValueError):
            unique(5000,'50.0')
