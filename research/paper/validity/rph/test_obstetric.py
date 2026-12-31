from unittest import TestCase
from obstetric import FOREST, pool, reconcile, substitute, tabulate


class Obstetric(TestCase):
    def test_replay(self):
        printed = {"GDM":(1.06,.68,1.65),"HDP":(1.08,.55,2.11),
                   "PE":(1.84,.77,4.37),"PTB":(1.33,.80,2.23),
                   "LGA":(1.43,.78,2.63),"SGA":(1.23,.75,2.04)}
        for key,expected in printed.items():
            self.assertEqual(tuple(round(x,2) for x in pool(FOREST[key])[:3]),expected)

    def test_overlap(self):
        def row(group,kg,plural,s,l,s2=None,l2=None):
            r = [None]*72
            r[1],r[34],r[49],r[50] = group,1,plural,kg
            r[68:72] = [s,l,s2,l2]
            return r
        rows = [row(0,"3.3547",0,1,0),row(1,3.3447,0,0,1),
                row(0,2,1,1,0,1,0)]
        totals,cells = tabulate(rows)
        self.assertEqual(totals["SGA_any"],[2,0])
        self.assertEqual(cells["SGA",0],(0,1,0,0))
        rows[0][50]=3354.7
        with self.assertRaises(ValueError):
            tabulate(rows)

    def test_mappings(self):
        table = {k:(v[-1][0],248,v[-1][2],201) for k,v in FOREST.items()}
        table.update(low=(14,232,13,180),high=(19,232,13,180),
                     SGA=(10,232,6,180),LGA=(38,232,27,180))
        totals = {k:v[::2] for k,v in table.items()}
        hits = reconcile(totals,table)
        self.assertEqual(hits["SGA"],["low"])
        self.assertEqual(hits["LGA"],["high"])
        self.assertEqual(sum(k in v for k,v in hits.items()),4)
        self.assertAlmostEqual(pool(substitute("SGA",(10,6)))[0],1.44934,places=5)
        totals["SGA"]=(14,13)
        with self.assertRaises(ValueError):
            reconcile(totals,table)
