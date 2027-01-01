from itertools import product
from pathlib import Path
import unittest
from vaultpeaks import rank,leaders,shifts


class Peaks(unittest.TestCase):
    def test_radius(self):
        for scores in product(range(3),repeat=5):
            rows={i:(i,score/3) for i,score in zip(range(-2,3),scores)}
            best=1
            expected=[]
            for r in range(3):
                subset={i:a for i,a in rows.items() if abs(i)<=r}
                low=min(v[1] for v in subset.values())
                if low<best:
                    expected.append((r,sorted(k for k,v in subset.items() if v[1]==low)))
                    best=low
            self.assertEqual(list(shifts(rows,1)),expected)

    def test_ties(self):
        rows={'a':(.1,),'b':(.1,),'c':(.5,)}
        self.assertEqual(leaders(rows,0),['a','b'])
        self.assertEqual(rank(rows,0,.1),'1-2')
        self.assertEqual(rank(rows,0,.5),'3')

    def test_report(self):
        lines=Path(__file__).with_name('vaultpeaks.txt').read_text().splitlines()
        wide=[line.split() for line in lines if line.startswith('250000 0 2 ')]
        self.assertEqual(sum(int(v[3]) for v in wide),5318)
        self.assertEqual([int(v[6]) for v in wide],[100,0,11,32])
        self.assertEqual([int(line.split()[3]) for line in lines
                          if line.startswith('new heel minimum')],[0,2294,3769,100259,241607])

    def test_missing(self):
        lines=Path(__file__).with_name('vaultpeaks.txt').read_text().splitlines()
        self.assertEqual([int(line.split()[4]) for line in lines if 'unmatched significant' in line],
                         [9,0,0,5])
        self.assertTrue(any(line.endswith("overall best rs151174669") for line in lines))
