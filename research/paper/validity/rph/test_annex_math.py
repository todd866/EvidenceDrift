from annex_math import *
from collections import Counter
import unittest


def ledger(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return list(csv.DictReader(f))


class Risk(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(bounds('1.20'),(F(239,200),F(241,200)))
        self.assertEqual(inverse('OR',F(250),F(3)),100)
        self.assertEqual(inverse('RR',F(300),F(3)),100)
        # Individually feasible at different baselines, incompatible jointly.
        a,b=feasible('RR',100,[199,200,201],['2.000']*3)
        self.assertGreater(a,b)
        a,b=feasible('OR',417,[516,849,967],['1.49','7.86','41.30'])
        self.assertLessEqual(a,b)

    def test_coverage(self):
        rows=ledger('annex_math')
        self.assertEqual(Counter(r['kind'] for r in rows),{'RR':19,'OR':67})
        subset={(r['page'],r['ordinal']) for r in rows if
                F(r['ratio_high'])<1 or F(r['ratio_low'])>1}
        cross=ledger('annex_sources')
        self.assertEqual(len(cross),len(subset))
        self.assertEqual(subset,{(r['page'],r['ordinal']) for r in cross})
        self.assertEqual(Counter(r['status'] for r in cross),dict(aligned=11,reversed=2,unresolved=5))

    def test_fixed_inputs(self):
        errors=[]
        for r in ledger('annex_math'):
            count=0
            x=int(r['baseline'])
            for target,ratio in zip(('low','target','high'),('ratio_low','ratio','ratio_high')):
                odds=F(r[ratio])
                y=x*odds
                if r['kind']=='OR':
                    y/=1+x*(odds-1)/1000
                count+=abs(int(r[target])-y)>F(1,2)
            errors.append(count)
        self.assertEqual((sum(errors),sum(map(bool,errors))),(56,37))
