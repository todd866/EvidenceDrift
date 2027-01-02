from unittest import TestCase
import os
from laggedpairs import *
from bitecounts import extract


class Checks(TestCase):
    def test_pairs(self):
        for i,j in permutations(range(1,7),2):
            for k in range(16):
                value = separation([(i,0),(j,k)])
                self.assertEqual(value==1,{i,j}=={2,5} and k%4==2)
                if k==0:
                    self.assertEqual(value,0)

    def test_aggregate(self):
        for q,n in product((0,1),range(1,9)):
            d = totals(q,n)
            self.assertEqual(sum(d.values()),4**n)
            self.assertTrue(all(sum(k)%2==q*n%2 for k in d))
        self.assertEqual(tv(totals(0,2),totals(1,2)),F(1,4))

    def test_lag(self):
        for t,q in product(range(16),range(2)):
            self.assertEqual(frame(t,q)[4]^frame(t+2,q)[1],q)
        self.assertGreater(majority(9,F(3,4)),F(95,100))
        self.assertLess(majority(7,F(3,4)),F(95,100))

    def test_paper(self):
        n,counts,rows = extract(os.environ['BITE_XML'])
        self.assertEqual((n,sum(counts),counts[-1]),(104,94,26))
        self.assertEqual(rows[0],('Pit bull',75,F(29,1000),F(853,100)))
        self.assertEqual(sum(r[1] for r in rows),973)
        self.assertEqual(rows[-1][1],593)
