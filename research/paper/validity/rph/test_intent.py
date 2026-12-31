import unittest
from intent import F,exact,tags,describe


class Intent(unittest.TestCase):
    def test_two_blocks(self):
        self.assertEqual(exact([((1,1),(0,1))]*2),F(1,2))
        self.assertEqual(exact([((2,2),(0,2))]),F(1,3))
        self.assertEqual(exact([((0,3),(0,1))]),1)

    def test_titles(self):
        self.assertEqual(tags('clinical pregnancy and live birth'),{'C','L'})
        self.assertEqual(tags('Biochemical Pregnancy Rate'),set())
        self.assertEqual(tags('Miscarriage after clinical pregnancy'),set())
        self.assertEqual(tags('Livebirth rate'),{'L'})

    def test_overlap(self):
        r=dict(industry=1,l=1,drug=1,year=2013,n=70)
        self.assertEqual(describe([r])[1],None)
        self.assertEqual(describe([r,dict(r,industry=0,l=0),dict(r,year=2018)])[1],
                         (1,1,1,100,1))

    def test_frozen_frame(self):
        import csv
        from pathlib import Path
        with Path(__file__).with_name('intent.csv').open() as f:
            rows=[{k:v if k=='study' else int(v) for k,v in r.items()} for r in csv.DictReader(f)]
        self.assertEqual(len({r['study'] for r in rows}),623)
        self.assertEqual(sum(r['old'] for r in rows),100)
        self.assertTrue(all(r['posted']==r['old'] and r['primary']<=r['l'] for r in rows))
        self.assertEqual(describe(rows,'primary'),(((1,98),(52,525)),(18,98,524,-9.36,.00186)))
        self.assertEqual(describe([r for r in rows if r['c'] and not r['old']])[0],
                         ((6,19),(49,154)))
