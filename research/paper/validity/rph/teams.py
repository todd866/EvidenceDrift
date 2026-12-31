"""Paired publications on eight videos. Conditional bounds, no patient data."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib
import sys

# Manual transcription, Ergonomics DOI 10.1080/00140139.2023.2221000 Table 6
EARLY=((487,531,643,953),(600,284,503,418))
EVENTS=(89,133)
REAL=(350,531,643,953)
SIM=(600,207,503,418)


def check(folder):
    f=folder/'swede-forward/PMC11629511.xml'
    if hashlib.sha256(f.read_bytes()).hexdigest()!='286c9b599f5b1242be83d2b7a7d441c0a91f6794eb19e3a9ebcf4a061d6a9cb5':
        raise ValueError('source changed')
    d=ET.parse(f)
    def text(x):
        return ' '.join(''.join(x.itertext()).split())
    data=d.findall('.//table-wrap')
    cases=[text(r[1]) for r in data[0].findall('.//tr')[1:]]
    rows=[[text(c) for c in r] for r in data[7].findall('.//tr')]
    if cases!=['IRL']*4+['SIM']*4 or [int(s.split()[0]) for s in rows[2][1:3]]!=list(EVENTS):
        raise ValueError('cases or events')
    if rows[3][1:4]!=['2477','1728','4205'] or '2476 from the IRL' not in text(d.find('body')):
        raise ValueError('check denominators')
    if '10.1080/00140139.2023.2221000' not in text(d.findall('.//ref-list/ref')[7]):
        raise ValueError('companion link')


def mean(counts,sizes):
    if not counts or len(counts)!=len(sizes) or any(n<=0 or not 0<=k<=n for k,n in zip(counts,sizes)):
        raise ValueError('invalid allocation')
    return sum(F(k,n) for k,n in zip(counts,sizes))/len(counts)


def allocate(events,sizes,cap,highest):
    counts=[0]*len(sizes)
    for j in sorted(range(len(sizes)),key=sizes.__getitem__,reverse=not highest):
        counts[j]=min(cap,events,sizes[j])
        events-=counts[j]
    if events:
        raise ValueError('infeasible cap')
    return tuple(counts)


def limits(real_total=2477):
    # Upper real mean: remove from the shortest, assign positives there first.
    # Lower simulated mean: preserve longest, place positives there first.
    short=EARLY[0][0]-(sum(EARLY[0])-real_total)
    if short<89 or short>487:
        raise ValueError('unsupported total')
    real=(short,*EARLY[0][1:])
    for r in range(23,90):
        hi=mean(allocate(89,real,r,True),real)
        for s in range(34,134):
            lo=mean(allocate(133,SIM,s,False),SIM)
            if hi>lo:
                yield r,s,hi,lo
                break


def exact_floor():
    # Under exchangeability, each assignment has a complementary assignment.
    return F(2,len(list(combinations(range(8),4))))


if __name__=='__main__':
    check(Path(sys.argv[1]))
    for total in (2477,2476):
        feasible=list(limits(total))
        print(total,'first and last',feasible[0],feasible[-1],
              'smallest shared concentration cap',min((max(F(r,89),F(s,133)),r,s) for r,s,_,_ in feasible))
    print('two-sided permutation floor',exact_floor())
