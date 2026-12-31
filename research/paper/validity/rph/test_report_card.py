import unittest
from fractions import Fraction as F
from report_card import envelope, rows


class Bounds(unittest.TestCase):
    def test_rounded_difference(self):
        result = envelope(*map(F,['-.202','.093','-.200','.101']),-1)
        self.assertEqual(result,(F(-2,1000),F(7,1000),F(195,1000),F(3,7),'never_excludes_zero'))

    def test_other_decisions(self):
        self.assertEqual(envelope(5,1,2,1,1)[-1],'always_excludes_zero')
        self.assertEqual(envelope(1,1,2,1,-1)[-1],'depends')
        self.assertEqual(envelope(1,1,1,1,-1,unit=F(0))[-1],'never_excludes_zero')
        with self.assertRaises(ValueError):
            envelope(1,-1,1,1,-1)

    def test_reject_cross_model_pairing(self):
        r = dict(table='x',column='1',measure='y',lag='3',base='1',se_base='.2',
                 change='1',se_change='.1')
        with self.assertRaises(KeyError):
            list(rows([r,dict(r,column='2',lag='1')]))

    def test_table_witness_and_saved_output(self):
        import csv
        import io
        from contextlib import redirect_stdout
        from pathlib import Path
        from report_card import main
        root = Path(__file__).parent
        with (root/'report_card.csv').open() as source:
            data = list(csv.DictReader(source))
        terms = {r['lag']:(F(r['change'])*2000,F(r['se_change'])*2000)
                 for r in data if (r['table'],r['column'],r['measure'])==('4.1','2','multiple')}
        self.assertEqual(terms,{'3':(-404,186),'1':(-400,202)})
        self.assertEqual(len(list(rows(data))),16)
        out = io.StringIO()
        with redirect_stdout(out):
            main()
        self.assertEqual(out.getvalue(),(root/'report_card_bounds.csv').read_text())
