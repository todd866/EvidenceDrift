import unittest
from annex_screen import check,scan
from septum import estimate


class Screen(unittest.TestCase):
    def test_conversion(self):
        self.assertFalse(check('OR',200,'1.85',116)[1])
        self.assertFalse(check('RR',485,'0.90',-48)[1])
        self.assertTrue(check('RR',500,'2.17',585)[1])

    def test_boundaries(self):
        s='RR 2.17 (0.75 to 6.32) 500 per 1,000 585 more per 1,000 (125 fewer to 2,660 more) RD 2% 0 per 1000 20 more per 1000'
        self.assertEqual([r[-1] for r in scan(s)],[1085,375,3160])

    def test_recalculation(self):
        self.assertEqual([round(x,2) for x in estimate(10,36,5,33)],[1.83,.70,4.81])

    def test_reported_findings(self):
        import csv
        from pathlib import Path
        root=Path(__file__).parent
        with (root/'annex_screen.csv').open() as f:
            flags=[r for r in csv.DictReader(f) if r['flag']=='1']
        self.assertEqual([int(r['implied']) for r in flags],[1225,1596,1085,3160,1443])
        with (root/'septum.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),8)
        for row in rows:
            self.assertEqual(row['matches_annex_triple']=='1',row['population']=='PP')
