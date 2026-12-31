"""Sharp margins-only bounds for three observed binary responses with missing data."""
from itertools import product
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from scipy.optimize import Bounds,LinearConstraint,milp

# -1 is missing, 0 no, 1 yes. Coordinates are PHQ-9, BDI-II, self-report.
patterns=list(product((-1,0,1),repeat=3))
def conflict(row):return int(0 in row and 1 in row)
def score(row):
    return conflict(row[:2]),conflict(row),int(row==(1,1,1))
design=np.array([[1]*27]+[[int(row[j]==b) for row in patterns] for j in range(3) for b in (1,0)])
outcomes=np.array(list(map(score,patterns))).T

def limits(n,answers):
    # (yes,no) pairs. Conflict requires one positive and one negative from
    # different questions. Every conflict uses a response outside any fixed item.
    def discord(a):
        yes,no=zip(*a)
        counts=[sum(x) for x in a]
        return max(0,max(yes)+max(no)-n),min(n,sum(yes),sum(no),sum(counts)-max(counts))
    y=[t[0] for t in answers]
    return (discord(answers[:2]),discord(answers),(max(0,sum(y)-2*n),min(y)))

def certify(n,answers):
    b=np.array([n]+[x for pair in answers for x in pair])
    targets=limits(n,answers)
    for c,pair in zip(outcomes,targets):
        for sign,v in zip([1,-1],pair):
            sol=milp(sign*c,integrality=np.ones(27),bounds=Bounds(0,n),
                     constraints=LinearConstraint(design,b,b),options={'mip_rel_gap':0})
            assert sol.success
            z=np.rint(sol.x).astype(int)
            assert (z>=0).all() and np.array_equal(design@z,b) and c@z==v
    return targets

def extract():
    xml=Path('PMC7029306.xml').read_bytes()
    assert sha256(xml).hexdigest()=='3b98cb7d4daa5c56ae09fcf914bccde57ef4e01745e66a5a7b5247a01ea7a844'
    table=list(ET.fromstring(xml).iter('table-wrap'))[3]
    assert table.find('label').text=='Table 4'
    rows={}
    for tr in table.iter('tr'):
        v=[''.join(c.itertext()).strip() for c in tr]
        if len(v)==1 and not v[0].startswith('Follow-up'):
            label=v[0]
        elif len(v)>1 and v[1] in ('2','6','12'):
            q=next(i for i,p in enumerate(('Patient Health','Beck Depression','Feeling better')) if label.startswith(p))
            for arm,i in enumerate((2,4)):
                yes=int(v[i+1].split()[0])
                total=int(v[i])
                assert 0<=yes<=total and (int(v[1]),arm,q) not in rows
                rows[int(v[1]),arm,q]=yes,total-yes
    assert len(rows)==18
    return rows

def transitions():
    xml=Path('PMC9344377.xml').read_bytes()
    assert sha256(xml).hexdigest()=='2396840e678a545af26ea2a7217fb4d0f34cf532050075098b68b35b5acc9bfb'
    text=' '.join(''.join(ET.fromstring(xml).itertext()).split())
    assert all(v in text for v in ('24.5%','9.6%','12.2%','21.5%','63.3%','68.9%'))
    # rows placebo, columns drug. Order Minimal, Non-specific, Large.
    for x in ([[122,0,93],[0,633,56],[0,0,96]],[[26,0,189],[0,633,56],[96,0,0]]):
        a=np.array(x)
        assert list(a.sum(1))==[215,689,96] and list(a.sum(0))==[122,633,245]
        print('per 1000 enter, leave Large',sum(a[:2,2]),sum(a[2,:2]))
if __name__=='__main__':
    r=extract()
    for n in (324,326):
        print('group sizes',n,329)
        for week in (2,6,12):
            margins=[[r[week,a,q] for q in range(3)] for a in range(2)]
            byarm=[certify(size,answers) for size,answers in zip([n,329],margins)]
            print(week,'opposite scales, any disagreement, positive on all',*byarm,
                  'combined',np.sum(byarm,axis=0).tolist())
            print('drug yes/n placebo yes/n crude difference pp and completion limits')
            for (a,b),(c,d) in zip(*margins):
                print(f'{a}/{a+b}',f'{c}/{c+d}',*[round(v*100,3) for v in
                      (a/(a+b)-c/(c+d),a/n-(329-d)/329,(n-b)/n-c/329)])
    transitions()
