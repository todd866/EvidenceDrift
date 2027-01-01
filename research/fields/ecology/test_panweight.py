from itertools import combinations, product
from statistics import mean
import unittest
from panweight import reference, statistics, records


class TestWeights(unittest.TestCase):
    def test_reference(self):
        rows = [(2,3,1,1),(3,1,1,1),(1,2,0,2)]
        choices = [[sum(i<f for i in pick) for pick in combinations(range(f+m),a+b)]
                   for f,m,a,b in rows]
        totals = list(map(sum,product(*choices)))
        obs,exp,tail = reference(rows)
        self.assertAlmostEqual(exp,mean(totals))
        self.assertAlmostEqual(tail,mean(abs(t-exp)>=abs(obs-exp) for t in totals))

    def test_harmonic(self):
        rows = [(8,2,6,2),(4,7,3,1)]
        obs,exp,_ = reference(rows)
        self.assertAlmostEqual(statistics(rows)[-1],
                               (obs-exp)/sum(f*m/(f+m) for f,m,a,b in rows))
        for x,y in zip(statistics(rows),statistics([(m,f,b,a) for f,m,a,b in rows])):
            self.assertAlmostEqual(x,-y)

    def test_same_id_two_groups(self):
        rows = [('ape',5,15,16,'M','F',1,0,0,g,'X','Y') for g in [1,2]]
        rows += [('ape',5,16,15,'F','M',1,1,0,g,'Y','X') for g in [1,2]]
        self.assertEqual(len(records(rows)),2)
        self.assertEqual(len({i for i,j,v in records(rows)}),1)
