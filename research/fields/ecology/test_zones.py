from itertools import product
import os
import unittest
from zones import bars, candidates, ranges, reversal, WIDTH, NISP, REAR, FRONT, CAPTION


class Checks(unittest.TestCase):
    def test_integer_window(self):
        for row in [(0,80,40),(114,35,0),(129,51,51)]:
            for slack in (2,3,5):
                brute = {}
                for n in range(1,45):
                    valid = [[k for k in range(n+1) if abs(k*WIDTH-x*n)<=slack*n]
                             for x in row]
                    if all(valid):
                        brute[n] = [(min(v),max(v)) for v in valid]
                self.assertEqual(dict(candidates(row,44,slack)),brute)

    def test_enumerated_allocations(self):
        opts = [{n:[(n//3,n//2)]*3 for n in sizes}
                for sizes in [(1,3),(2,5),(2,3),(1,4,6),(1,3)]]
        direct = []
        for ns in product(*opts):
            for counts in product(*(range(n//3,n//2+1) for n in ns)):
                direct.append((sum(ns),sum(ns[:2]),sum(counts[:2]),
                               sum(ns[2:4]),sum(counts[2:4])))
        self.assertEqual(reversal(opts,(0,1),(2,3)),
                         max(row for row in direct if row[2]*row[3]>=row[4]*row[1]))
        for total in {row[0] for row in direct}:
            rates = [a/n for t,n,a,_,_ in direct if t==total]
            self.assertEqual(ranges(opts,(0,1),total),[(min(rates),max(rates))]*3)

    def test_sector_claims(self):
        data = bars(os.environ["SUP"])
        self.assertEqual((len(data),sum(NISP)),(16,7657))
        self.assertTrue(max(data[i][0] for i in FRONT)+5 <= 134)
        self.assertTrue(min(data[i][0] for i in REAR)-5 >= 139)
        for slack, limit in [(3,6256),(5,6421)]:
            opts = [dict(candidates(r,n,slack)) for r,n in zip(data,NISP)]
            self.assertEqual(reversal(opts,FRONT,REAR)[0],limit)
            for (_,hi),(lo,_) in zip(ranges(opts,FRONT,CAPTION),ranges(opts,REAR,CAPTION)):
                self.assertLess(hi,lo)
