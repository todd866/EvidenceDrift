import unittest
from birth_links import links
from birth_recovery import recover


class Links(unittest.TestCase):
    def test_route(self):
        a='NCT12345678'
        records={a:{'referencesModule':{'references':[dict(type='DERIVED',pmid='9')]}}}
        docs={'9':dict(abstractText='nct12345678 and NCT12345678, live-birth'),
              '8':dict(abstractText='NCT123456789 live births')}
        r,=links(records,docs)
        self.assertEqual((r['via'],r['live']),('ABSTRACT+DERIVED',1))

    def test_shared(self):
        frame={k:dict(industry='1',numeric_L='0',results='0') for k in 'ab'}
        e=[dict(nct=k,pmid='33534895',via='ABSTRACT',live='1') for k in frame]
        self.assertEqual([r[5] for r in recover(frame,e)],['shared','shared'])
        for r in e:
            r['pmid']='33992421'
        with self.assertRaises(ValueError):
            list(recover(frame,e))

    def test_inequality(self):
        from birth_links import plain
        for text in ('P <0.05, live birth 22% vs 17%, age >30',
                     'P &lt;0.05, live birth 22% vs 17%, age &gt;30'):
            self.assertEqual(plain('<i>'+text+'</i>'),'P <0.05, live birth 22% vs 17%, age >30')

    def test_named_trials(self):
        frame={k:dict(industry='1',numeric_L='0',results='0')
               for k in ['NCT03740737','NCT03738618']}
        edges=[dict(nct=k,pmid='40714031',via='ABSTRACT',live='1') for k in frame]
        self.assertEqual([r[5] for r in recover(frame,edges)],['numeric','numeric'])

    def test_review_alignment(self):
        import csv
        from pathlib import Path
        from blind_birth import candidates
        here=Path(__file__).parent
        with (here/'blind_review.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual([(int(r['code']),r['nct']) for r in rows],
                         [(i,key) for i,(key,_) in enumerate(candidates(),1)])
        with (here/'birth_recovery.csv').open() as f:
            accepted={r['nct'] for r in csv.DictReader(f) if r['status']=='numeric'}
        self.assertTrue(all(r['gemini'] in {'Y','N','U'} for r in rows))
        screen={r['nct'] for r in rows if r['gemini']=='Y'}
        self.assertEqual((len(accepted),len(screen),len(screen & accepted)),(56,56,53))
