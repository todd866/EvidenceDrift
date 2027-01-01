"""Reconstruct Table 1 and bound rival-specific early reaches."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import re
import sys
import pymupdf


def recover(value,n):
    # Allow either truncation or rounding through two decimal places.
    matches = [k for k in range(n+1) if abs(Q(k,n)-value)<Q(1,100)]
    if len(matches)!=1:
        raise ValueError('ambiguous or incompatible display')
    return matches[0]


def read(path):
    assert sha256(path.read_bytes()).hexdigest()=='8e234d89b17bb5b85a2fa59518d080c669504a0862fb93b604ee5adcb2e0e6ae'
    with pymupdf.open(path) as doc:
        page = doc[2].get_text()
    table = page.split('Approach \nnoisy piece\n')[1].split('\nAll\n')[0].splitlines()
    rows = []
    for pos in range(0,len(table),6):
        m = int(re.search(r'\((\d+)\)',table[pos])[1])
        values = list(map(Q,table[pos+1:pos+6]))
        rows.append((m,*[recover(v,2*m) for v in values[:4]],recover(values[-1],6)))
    assert len(rows)==8 and sum(r[0] for r in rows)==27
    return rows


def signed(values):
    diffs = [x for x in values if x]
    ranks = [1+sum(abs(y)<abs(x) for y in diffs)+Q(sum(abs(y)==abs(x) for y in diffs)-1,2)
             for x in diffs]
    plus = sum(t for t,x in zip(ranks,diffs) if x>0)
    total = sum(ranks)
    tails = sum(abs(2*sum(w*s for w,s in zip(ranks,bits))-total)>=abs(2*plus-total)
                for bits in product([0,1],repeat=len(ranks)))
    return len(diffs),str(plus),str(Q(tails,2**len(diffs)))


def allocations(m,a,b):
    # Conditional benchmark. Allocate a quiet and b noisy reaches independently
    # among 2m distinct slots for each condition, preserving individual totals.
    states = Counter({(0,0,0,0):1})
    for _ in range(m):
        nxt = Counter()
        for (u,v,less,more),weight in states.items():
            for x,y in product(range(3),repeat=2):
                if u+x<=a and v+y<=b:
                    nxt[u+x,v+y,less+(y<x),more+(y>x)] += weight*comb(2,x)*comb(2,y)
        states = nxt
    out = Counter({(l,h):w for (u,v,l,h),w in states.items() if (u,v)==(a,b)})
    assert sum(out.values())==comb(2*m,a)*comb(2*m,b)
    return out


def combine(rows):
    joint = Counter({(0,0):1})
    for m,_,_,a,b,_ in rows:
        nxt = Counter()
        for (i,j),ways in allocations(m,a,b).items():
            for (l,h),weight in joint.items():
                nxt[l+i,h+j]+=weight*ways
        joint = nxt
    return joint


def report(rows):
    print('pairs, two silent/noisy, single silent/noisy, solo correct',*map(sum,zip(*rows)))
    for title,diff in [('two silent minus noisy',[Q(x-y,2*m) for m,x,y,*_ in rows]),
                       ('single silent minus noisy',[Q(a-b,2*m) for m,_,_,a,b,_ in rows]),
                       ('alone minus half',[Q(k-3,6) for *_,k in rows])]:
        print(title,'mean',float(sum(diff)/len(rows)),'positive/tie/negative',
              *(sum((x>0)-(x<0)==z for x in diff) for z in [1,0,-1]))
        print('nonzero, W+, two-sided sign-flip p',*signed(diff))
    correct = sum(row[-1] for row in rows)
    print('two-sided independent fair guesses',2*sum(comb(48,k) for k in range(correct,49))/2**48)
    consistent = [r for r in rows if r[1]>r[2] and r[3]>r[4]]
    print('quiet advantage twice: animals, pairs, solo above half',len(consistent),sum(r[0] for r in consistent),sum(r[-1]>3 for r in consistent))
    for i in [1,3]:
        changes = [r[i]-r[i+1] for r in rows]
        print('pooled quiet minus noisy leave one animal out',sorted(sum(changes)-x for x in changes))
    joint = combine(rows)
    print('joint count combinations',len(joint),'slot allocations',sum(joint.values()))
    for label,fn in [('fewer noisy',lambda l,h:l),('more noisy',lambda l,h:h),
                     ('unequal',lambda l,h:l+h),('net fewer',lambda l,h:l-h)]:
        vals = [fn(*cell) for cell in joint]
        print(label,min(vals),max(vals),'conditional mean',
              round(sum(fn(*cell)*w for cell,w in joint.items())/sum(joint.values()),3))
    print('possible fewer noisy and corresponding counts with more noisy')
    for l in sorted(set(x for x,_ in joint)):
        ys = sorted(y for x,y in joint if x==l)
        print(l,ys)


if __name__=='__main__':
    report(read(Path(sys.argv[1])))
