"""Recover latent 2x2 counts from rounded LR pairs without primary exposure margins."""
from decimal import Decimal
from pathlib import Path
import sys
from lr_trace import reported, ratios, N, COUNTS


def ceil(a,b):
    return (a+b-1)//b


def feasible(n,x,y,e):
    """Return exposed cases and inclusive range of exposed noncases.

    x,y in hundredths. Accept both ties. Both negative and positive test
    groups must occur among noncases for finite uncorrected ratios.
    """
    if not (0 < e < n and x >= 0 and y > 0):
        raise ValueError('unsupported count or ratio')
    d=n-e
    for a in range(e+1):
        t=200*a*d
        u=200*(e-a)*d
        lo=max(1,ceil(t,(2*x+1)*e),d-u//((2*y-1)*e))
        hi=min(d-1,t//((2*x-1)*e) if x else d-1,d-ceil(u,(2*y+1)*e))
        if lo<=hi:
            yield a,lo,hi


def matches(shown,computed):
    return all(len(s)==len(c) and all(abs(x-y)<=.005000001 for x,y in zip(s,c))
               for s,c in zip(shown,computed,strict=True))


def points(pair):
    vals=[Decimal(str(r[0]))*100 for r in pair]
    if any(v!=int(v) for v in vals):
        raise ValueError('expected hundredths')
    return tuple(map(int,vals))


def solve(pair,domain):
    x,y=points(pair)
    totals=set()
    fits=[]
    for e in domain:
        for a,l,h in feasible(N,x,y,e):
            totals.add(e)
            for b in range(l,h+1):
                if matches(pair,ratios(a+b,a,e)):
                    fits.append((e,a,b))
    return totals,fits


def replay(folder):
    data=reported(folder)
    for end in ('Composite b','ICH'):
        shared=set(range(1,N-1))
        for name in COUNTS:
            pair=data[name,end]
            shared={e for e in shared if next(feasible(N,*points(pair),e),None)}
        if len(shared)!= {'Composite b':720,'ICH':913}[end]:
            raise ValueError('point count changed')
        print(end,'point totals',len(shared),min(shared),max(shared))
        # Aggregate first. Its intervals sharply restrict the remaining search.
        anchor=next(iter(COUNTS))
        _,fits=solve(data[anchor,end],range(1,N-1))
        domain={e for e,a,b in fits}
        if end=='Composite b' and fits!=[(22,6,428)]:
            raise ValueError('aggregate changed')
        joint=domain.copy()
        rejected=set()
        print('aggregate with intervals',len(fits),sorted(domain)[:15])
        for name in list(COUNTS)[1:]:
            ts,ci=solve(data[name,end],sorted(domain))
            joint.intersection_update(e for e,a,b in ci)
            if not ts:
                rejected.add(name)
        expected={'Warfarin only','Aspirin only','Other antiplatelet only'}
        if (joint,rejected)!=((set(),expected) if end=='Composite b' else ({112},set())):
            raise ValueError('joint reconstruction changed')
        print('joint',sorted(joint),'incompatible even without individual intervals',sorted(rejected))


if __name__=='__main__':
    replay(Path(sys.argv[1]))
