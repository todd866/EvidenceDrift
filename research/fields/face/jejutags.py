"""Aggregate allele margins and pairwise r² around the Jeju marker."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import sys
from jejupool import panel, GROUPS

TARGET = 'rs66930627'
SIDES = [('rs10917724',161704696,'A'),('rs67618914',161704842,'G')]
PREFIX = '1000GENOMES:phase_3:'


def limits(n,x,y):
    # All pairs of binary allele columns with these margins.
    if min(x,y,n-x,n-y)==0:
        return None
    denom = x*y*(n-x)*(n-y)
    return max(Q((n*k-x*y)**2,denom) for k in (max(0,x+y-n),min(x,y)))


def nearby(root,marker,pos,alt,counts):
    data = json.loads((root/marker).read_text())
    assert data['name']==marker
    assert any(m['assembly_name']=='GRCh38' and m['seq_region_name']=='1'
               and m['start']==m['end']==pos and m['strand']==1 for m in data['mappings'])
    a = {k:{} for k in counts}
    for v in data['populations']:
        if v['population'].startswith(PREFIX):
            a[v['population'][len(PREFIX):]][v['allele']] = v['allele_count']
    ld = {}
    for v in json.loads((root/(marker+'.ld')).read_text()):
        assert {v['variation1'],v['variation2']}=={TARGET,marker}
        if v['population_name'].startswith(PREFIX):
            k = v['population_name'][len(PREFIX):]
            assert k not in ld
            ld[k] = float(v['r2'])
    for k,(x,n) in counts.items():
        assert sum(a[k].values())==n and set(a[k])<={alt,'T' if alt=='A' else 'C'}
        y = a[k].get(alt,0)
        cap = limits(n,x,y)
        if k in ld:
            assert cap is not None and 0<=ld[k]<=float(cap)+.0001
    return {k:(a[k].get(alt,0),ld.get(k)) for k in counts}


def reweight(n,x,y,r,target):
    # Fractional tables. Missing r² leaves the entire feasible interval.
    lo,hi = max(0,x+y-n),min(x,y)
    d = x*y*(n-x)*(n-y)
    options = [lo,hi]
    if r is not None:
        options = []
        for sign,end in [(-1,lo),(1,hi)]:
            if r <= (n*end-x*y)**2/d + .0001:
                options.append(min(hi,max(lo,(x*y+sign*(r*d)**.5)/n)))
    values = [target*k/x+(1-target)*(y-k)/(n-x) for k in options]
    return min(values),max(values)


def fmt(v):
    return 'NA' if v is None else f'{float(v):.4f}'


def main(root):
    counts = panel(json.loads((root/'var').read_text()))
    sides = [nearby(root,*spec,counts) for spec in SIDES]
    print('canonical aggregate digest',sha256(json.dumps(sides,sort_keys=True).encode()).hexdigest())
    print('panel n target_C left_A cap reported right_G cap reported')
    for region,members in GROUPS.items():
        for k in members.split()+[region]:
            x,n = counts[k]
            row = []
            for side in sides:
                y,r = side[k]
                row.extend([y,fmt(limits(n,x,y)),fmt(r)])
            print(k,n,x,*row)
    print('hypothetical standardized A,G at C=.33')
    for region in ['EAS','EUR','SAS']:
        for k in GROUPS[region].split():
            x,n = counts[k]
            print(k,*("-".join(map(fmt,reweight(n,x,*v[k],.33))) for v in sides))
    print('reported r2 >= .8 / returned / samples, maximum possible strong panels')
    for marker,side in zip(SIDES,sides):
        for region,members in GROUPS.items():
            group = members.split()
            r = [side[k][1] for k in group if side[k][1] is not None]
            allowed = sum((limits(counts[k][1],counts[k][0],side[k][0]) or 0)>=Q(4,5)
                          for k in group)
            print(marker[0],region,sum(x>=.8 for x in r),len(r),len(group),allowed)


if __name__=='__main__':
    main(Path(sys.argv[1]))
