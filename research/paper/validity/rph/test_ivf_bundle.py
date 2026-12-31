import unittest
from ivf_bundle import ROWS,BASE,mh,sensitivity,scenarios


class Bundle(unittest.TestCase):
    def test_figure(self):
        rows=[ROWS[k] for k in BASE]
        self.assertEqual(tuple(map(sum,zip(*rows))),(379,1021,392,1016))
        for row,expected in zip(rows,[.96,.92,.88,1.08,1.06]):
            self.assertEqual(round(mh([row])[0],2),expected)
        self.assertEqual([round(x,2) for x in mh(rows)],[.96,.86,1.07])
        self.assertEqual(round(sensitivity(rows)[0],2),2.01)

    def test_flip(self):
        row=list(scenarios())[2]
        self.assertEqual(row[:3],['add_Zhang',6,2601])
        self.assertLess(float(row[5]),1)
        self.assertLess(float(row[7]),50)
        self.assertGreater(float(row[-1]),1)

    def test_reverse_arms(self):
        x,y,z=mh(ROWS.values())
        for actual,target in zip(mh([r[2:]+r[:2] for r in ROWS.values()]),[1/x,1/z,1/y]):
            self.assertAlmostEqual(actual,target)
