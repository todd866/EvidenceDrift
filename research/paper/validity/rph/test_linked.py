import unittest
from linked import earlier,index


class Links(unittest.TestCase):
    def test_intervals(self):
        self.assertEqual(earlier('2020-01-01','2020-12-31'),'?')
        self.assertEqual(earlier('2020-02-01','2020-03'),'<')
        self.assertEqual(earlier('2020-02-29','2020-02'),'?')
        self.assertEqual(earlier('2020-02-29','2019'),'>')

    def test_merge(self):
        k='NCT01234567'
        d={k:{'protocolSection':{'referencesModule':{'references':[dict(type='RESULT',pmid='1')]}}}}
        e={'MED:1':dict(title=k,abstractText=k,TITLE_ABS=True)}
        a,=index(d,e,{k:dict.fromkeys(('posted_on','submitted_on','start','primary_end'),'2020')})
        self.assertEqual(a['route'],'RESULT+TEXT')

    def test_snapshot(self):
        import csv
        from pathlib import Path
        with Path(__file__).with_name('linked.csv').open() as f:
            d=list(csv.DictReader(f))
        self.assertEqual(len({(r['study'],r['ref']) for r in d}),360)
        result=[r for r in d if 'RESULT' in r['route']]
        self.assertEqual(len(result),48)
        self.assertEqual(sum(r['start']=='<' for r in result),19)
        self.assertEqual({r['ref'] for r in d if r['posted_on']=='<' and r['start']!='<'},
                         {'MED:19617207','MED:21067858'})
        self.assertEqual(sum(r['start']=='<' and 'TEXT' in r['route'] for r in d),1)
