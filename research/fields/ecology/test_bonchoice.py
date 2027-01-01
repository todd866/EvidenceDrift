from itertools import product, combinations
import os
import unittest
from bonchoice import read, distribution, F, Path, Counter, pymupdf, sha256, splits


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ['BON_DATA'])
        cls.studies = read(cls.root/'m1')
        cls.rows = [(a,b) for _,a,b,d in cls.studies[2].values()]

    def test_protocol(self):
        path = self.root/'paper'
        self.assertEqual(sha256(path.read_bytes()).hexdigest(),
                         '00e46317e6c76d6a9656acd58866effc3df703f76fb113852255ef303eb34571')
        with pymupdf.open(path) as doc:
            methods = ' '.join(doc[10].get_text().split())
            self.assertIn('less-preferred experimenter was assigned the role of hinderer', methods)
            self.assertIn('same order repeated in both baseline and test trials', methods)
            self.assertIn('p = 0.032',doc[4].get_text())

    def test_choices(self):
        self.assertEqual(tuple(map(sum,zip(*self.rows))), (21,31))
        self.assertEqual(Counter(b-a for a,b in self.rows), {-1:3,0:5,1:7,2:3})
        _,s2,_,s4 = self.studies
        both = [n for n in s2.keys() & s4.keys() if s2[n][0]>=9]
        self.assertEqual(len(both),11)
        self.assertTrue(all(s2[n][0]==s4[n][0] for n in both))
        self.assertEqual(sum(s2[n][1]>4 and s4[n][1]>s4[n][2] for n in both),2)

    def test_direct_enumeration(self):
        options = []
        for a,b in self.rows:
            if a == b:
                continue
            choices = []
            for x,y in [(a,b),(b,a)]:
                for first in (True,False):
                    use_a = x < 2 or (x == 2 and first)
                    choices.append((y-x) if use_a else (x-y))
            options.append(choices)
        # Collapse duplicated signs into their multiplicities before cartesian product.
        out, ranked = Counter(), Counter()
        for case in product(*(Counter(c).items() for c in options)):
            total = signed = 0
            freq = 1
            for delta,m in case:
                total += delta
                signed += {-2:-24,-1:-11,1:11,2:24}[delta]
                freq *= m
            out[total] += freq
            ranked[signed] += freq
        for counts, flag in [(out,False),(ranked,True)]:
            self.assertEqual({k:F(v,4**13) for k,v in counts.items()},
                             distribution(self.rows,'blocks',ranked=flag))

    def test_trial_orders(self):
        for m in range(9):
            counts = Counter(sum(j < 4 for j in c) for c in combinations(range(8),m))
            self.assertEqual({i:F(v,sum(counts.values())) for i,v in counts.items()},
                             {i:p for i,j,p in splits(min(m,4),max(0,m-4),'trials')})
