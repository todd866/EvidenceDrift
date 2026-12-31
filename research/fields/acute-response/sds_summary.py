"""Check the frozen aggregate extract independently of registry refreshes."""
import csv
from pathlib import Path
from fractions import Fraction as F
with Path(__file__).with_name('sds_registry.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
assert len({r['nct'] for r in rows})==len(rows)==42
for r in rows:
    arms=[tuple(map(int,p.split('/'))) for p in r['by_arm_madrs_sds'].split(',')]
    assert all(len(p)==2 and min(p)>=0 for p in arms)
    assert sum(a for a,b in arms)==int(r['madrs'])
    assert sum(b for a,b in arms)==int(r['sds'])
    assert sum(max(a-b,0) for a,b in arms)==int(r['minimum_outside'])
def summary(group):
    pairs=[(int(r['madrs']),int(r['sds'])) for r in group]
    counts=(len(group),sum(a>b for a,b in pairs),sum(a==b for a,b in pairs),
            sum(a<b for a,b in pairs),sum(100*b<85*a for a,b in pairs),
            sum(a for a,b in pairs),sum(b for a,b in pairs),
            sum(int(r['minimum_outside']) for r in group))
    print(counts,'minimum outside %',round(100*float(F(counts[-1],counts[-3])),2))
    return counts
assert summary(rows)==(42,27,14,1,8,17422,16082,1343)
for flag in ['1','0']:
    summary([r for r in rows if r['vortioxetine_arm']==flag])
# NCT numbers in Table 1 of PMC5346512, independent of drug name screen
meta=set('00635219 00735709 01140906 01153009 01163266 01255787 00672958 00672620 01179516'.split())
assert summary([r for r in rows if r['nct'][3:] in meta])[0]==6
summary([r for r in rows if r['work_rule']=='exception'])
