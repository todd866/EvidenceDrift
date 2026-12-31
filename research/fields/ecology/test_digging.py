import os
import unittest
from itertools import combinations
from digging import workbook,pairs,match,robust,best,read


class TestPairing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=workbook(os.environ['ARCHIVE'])

    def test_read(self):
        with self.assertRaises(ValueError):
            read(b'change')
        self.assertEqual(len(self.rows),212)
        self.assertEqual(len({p['A'] for p in self.rows}),212)
        self.assertTrue(all(.69999*p['U']<=p['V']<=.95001*p['U'] for p in self.rows))

    def test_radius(self):
        edges=pairs(self.rows,'South')
        self.assertEqual(len(edges),1225)
        self.assertAlmostEqual(min(e[0] for e in edges if e[1]>=1000),6.896011,places=5)
        e7=[e for e in edges if e[0]<=7 and e[1]>=500]
        self.assertEqual(len(e7),2)
        self.assertEqual(len({e[2] for e in e7}),1)

    def test_delete_every_plot(self):
        for region in ('South','West','Southeast'):
            edges=pairs(self.rows,region)
            for radius in (1,2.5,5,7,10,20):
                take=[e for e in edges if e[0]<=radius]
                self.assertAlmostEqual(robust(take),
                    min(best(e for e in take if p['A'] not in e[2:]) for p in self.rows))

    def test_match_all_small_graphs(self):
        edges=[(0,0,i,j) for i in range(3) for j in range(3)]
        for n in range(10):
            for subset in combinations(edges,n):
                expected=max(k for k in range(4) if any(
                    len({e[2] for e in c})==len({e[3] for e in c})==k
                    for c in combinations(subset,k)))
                self.assertEqual(match(subset),expected)
