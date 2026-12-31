import unittest
from crosslinks import build,stats,group


class Crosslinks(unittest.TestCase):
    def test_overlap(self):
        p=dict(statusModule=dict(startDateStruct=dict(date='2020-07')),
               referencesModule=dict(references=[dict(type=t,pmid='1') for t in
                                                  ['RESULT','DERIVED','RESULT']]))
        a,=build({'x':{'a':p},'y':{'a':p,'excluded':p}},{'1':'2018-01-01'},{'excluded'})
        self.assertEqual((a['route'],a['search'],a['gap']),('DERIVED+RESULT','x|y',1))

    def test_unknown(self):
        rows=[dict(study='a',pmid=i,route='RESULT',relation=t,gap=0)
              for i,t in enumerate(['<','?'])]
        counts=stats(group(rows,'RESULT'))
        self.assertEqual((counts['affected'],counts['all_early'],counts['equal']),(1,0,50))

    def test_external_replication(self):
        import csv
        from pathlib import Path
        from crosslinks import examples
        with Path(__file__).with_name('crosslinks.csv').open() as f:
            rows=list(csv.DictReader(f))
        a,b=group(rows,'RESULT'),group(rows,'DERIVED')
        self.assertEqual(examples(rows),('NCT02748330','NCT02263352'))
        self.assertEqual(len(a.keys() & b.keys()),561)
        self.assertEqual((stats(a)['early'],stats(b)['early']),(1267,1))
        self.assertEqual(stats(a)['gap'],1004)
        lost=[k for k,v in a.items() if all(x['relation']=='<' for x in v)]
        self.assertEqual(len(lost),195)
        self.assertEqual(sum(any(x['relation']=='>' for x in b.get(k,[])) for k in lost),71)
