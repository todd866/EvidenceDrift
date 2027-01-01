import os
import re
import unittest
from itertools import product
from math import comb, prod
import pymupdf
from capstay import NATURAL, FEEDING, PLACES, rates, split, exact, fills, F


class Responses(unittest.TestCase):
    def test_source(self):
        with pymupdf.open(os.environ['SOURCE_PDF']) as doc:
            s = ' '.join(' '.join(doc[i].get_text() for i in (9,10)).split()).split('Results')[-1]
        counts = list(map(int,re.findall(r'(\d+) \([\d.]+%\) elicited',s)))
        self.assertEqual(list(map(int,re.findall(r'(\d+) (?:call bouts|bouts of alarm)',s))),
                         [NATURAL[0],FEEDING[0]])
        self.assertEqual(counts,[x for n,e,v in (NATURAL,FEEDING) for x in (e,v,n-e-v)])
        pairs = re.findall(r'(\d+) of (\d+) observations',s)
        self.assertEqual([(int(a),int(b)) for a,b in pairs],
                         [(PLACES[i][k],PLACES[i][0]) for k,idx in [(1,(1,0,2)),(2,(0,1,2))] for i in idx])

    def test_gaps(self):
        self.assertEqual(sum(split(NATURAL,FEEDING)), F(12,44)-F(8,105))
        self.assertEqual(tuple(a-sum(b) for a,b in zip(FEEDING,zip(*PLACES))),(4,0,0))
        self.assertEqual(len(set(fills())),15)
        for p in fills():
            self.assertEqual(tuple(map(sum,zip(*p))),FEEDING)
            for i in (0,2):
                self.assertGreater(rates(p[1])[0]-rates(p[i])[0],F(1,5))

    def test_tails(self):
        n,e,v = zip(*PLACES)
        self.assertEqual(round(float(exact(n,e)),3),.041)
        self.assertEqual(round(float(exact(n,v)),3),.360)
        for p in fills():
            totals = tuple(row[0] for row in p)
            def mass(row):
                return prod(map(comb,totals,row))
            weights = [mass(row) for row in product(*(range(t+1) for t in totals)) if sum(row)==31]
            hits = (7,10,14)
            self.assertEqual(exact(totals,hits),F(sum(w for w in weights if w<=mass(hits)),sum(weights)))
