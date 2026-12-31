import unittest
from sbu_pairs import data,split,odds


class Pairs(unittest.TestCase):
    def test_identity(self):
        arms=data()
        for pair in arms.values():
            planned,actual,selection,events=split(pair)
            self.assertEqual(actual,planned*selection*events)
        self.assertEqual(sum(split(p)[2]>1 for p in arms.values()),6)
        self.assertEqual(sum(split(p)[3]!=1 for p in arms.values()),1)

    def test_figures(self):
        for i,counts,estimate in [(0,(774,1700,828,1742),(1.16,.94,1.45)),
                                  (1,(773,1583,827,1466),(1.49,1.13,1.96))]:
            rows=[v[i] for v in data().values()]
            self.assertEqual(tuple(map(sum,zip(*rows))),counts)
            self.assertEqual(tuple(round(x,2) for x in odds(rows)[0][:3]),estimate)
