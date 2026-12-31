import unittest
from first import timing,sponsors,deletions


class Timing(unittest.TestCase):
    def test_precision(self):
        def test(x):
            return timing(x,'2016-02','2017')
        self.assertEqual(test('2016-01-31'),'before')
        self.assertEqual(test('2016-02-29'),'unclear')
        self.assertEqual(test('2016-03'),'during')
        self.assertEqual(test('2017-12-31'),'unclear')
        self.assertEqual(test('2018'),'after')
        self.assertEqual(timing('2019','2018',''),'unclear')

    def test_repeat(self):
        a=dict(industry=1,sponsor='a',primary=1)
        b=dict(a,sponsor='b',primary=0)
        self.assertEqual(sponsors([a,a,b]),(2,2,50))
        self.assertEqual(deletions([a,a,b,dict(b,industry=0,sponsor='c')]),(0,100))

    def test_reproductive(self):
        import csv
        from collections import Counter
        from pathlib import Path
        from first import describe
        with Path(__file__).with_name('first.csv').open() as f:
            rows=[{k:int(v) if k in ('industry','n','drug','year','primary') else v
                   for k,v in r.items()} for r in csv.DictReader(f) if r['reproductive']=='1']
        self.assertEqual(len(rows),459)
        self.assertEqual(Counter(r['first'] for r in rows),
                         dict(before=129,during=145,after=111,unclear=74))
        self.assertEqual(sum(r['submission']=='after' for r in rows),102)
        self.assertEqual(sum(r['first']=='before' and
            timing(r['last_post'],r['start'],r['primary_end'])=='after' for r in rows),125)
        self.assertEqual(describe(rows,'primary')[0],((1,71),(52,388)))
