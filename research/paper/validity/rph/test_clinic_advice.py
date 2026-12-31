import unittest
from clinic_advice import summarize


class Advice(unittest.TestCase):
    def test_repeat_clinic_and_exact_threshold(self):
        self.assertEqual(summarize([('a',-50),('a',-49),('b',0),('c',1)]),
                         [4,2,1,1,1,3,1])

    def test_empty(self):
        self.assertEqual(summarize([]),[0]*7)

    def test_linked_claim_and_counterexample(self):
        import csv
        import json
        from pathlib import Path
        root = Path(__file__).parent
        first, second = json.loads((root/'rate_claims.json').read_text())['claims']
        self.assertEqual(first['links_to'],second['url'])
        example = second['reported_example']
        with (root/'clinic_advice.csv').open() as f:
            row, = [r for r in csv.DictReader(f) if r['scope']=='published'
                    and r['age']==example['age'] and int(r['year'])==example['year']]
        x = int(row['national_X_tenths'])
        i = int(row['national_I_tenths'])
        self.assertEqual((x,i),(example['transfer_tenths'],example['intended_tenths']))
        for claim in (first,second):
            self.assertEqual((claim['operator'],claim['quantifier']),('>','all'))
            self.assertLess(x,i)
            self.assertGreater(int(row['lower']),0)
