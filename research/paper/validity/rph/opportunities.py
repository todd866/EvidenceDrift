"""Measure review opportunities and evaluate matched controls without releasing texts."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import re
import sys
from xml.etree import ElementTree as ET
from calibration import plan,read
from panel_audit import trauma


def features(path):
    def clean(node):
        return ' '.join(' '.join(node.itertext()).split()) if node is not None else ''
    root=ET.parse(path)
    tables=[]
    for i,tab in enumerate(root.findall('.//table-wrap')):
        tables.append(str(i+1)+' '+clean(tab.find('caption'))[:190]+'\n'+'\n'.join(
            '|'.join(clean(c) for c in row) for row in tab.findall('.//tr')))
    full='\n'.join(tables)
    excerpt=full[:13000]
    return len(re.findall(r'\d+(?:[.,]\d+)*',excerpt)),len(tables),int(len(full)>13000)


def conditional(groups):
    """Exact two-sided deviation of flagged exposure sum, conditional on batch totals."""
    freq=Counter({0:1})
    obs=0
    expectation=Fraction()
    for g in groups:
        m=sum(f for x,f in g)
        obs+=sum(x*f for x,f in g)
        expectation+=Fraction(m*sum(x for x,f in g),len(g))
        local=Counter(sum(s) for s in combinations([x for x,f in g],m))
        out=Counter()
        for a,n in freq.items():
            for b,k in local.items():
                out[a+b]+=n*k
        freq=out
    extreme=sum(v for t,v in freq.items() if abs(t-expectation)>=abs(obs-expectation))
    return obs,float(expectation),extreme/sum(freq.values())


def cohort(folder):
    accepted,pending=trauma(folder)
    if pending:
        raise ValueError(f'pending: {len(pending)}')
    ids=json.loads((folder/'lineage-review/frozen.json').read_text())
    flags={p['id']:int(p['finding'] is not None) for p in accepted}
    if any(p['finding'] is not None and (not isinstance(p['finding'],str)
            or not p['finding'].strip()) for p in accepted):
        raise ValueError('empty finding')
    data=[]
    for i,key in enumerate(ids):
        path=sorted(folder.glob(key+'.*xml'))[-1]
        data.append((i//4,key,flags[key],*features(path)))
    return data


def report(data):
    print('screen positives',sum(r[2] for r in data),'of',len(data))
    ordered=sorted(data,key=lambda r:(r[3],r[1]))
    for j in range(0,len(ordered),29):
        g=ordered[j:j+29]
        print('numeric tokens',g[0][3],g[-1][3],sum(r[2] for r in g),len(g))
    for k in (3,4,5):
        groups=defaultdict(list)
        for r in data:
            groups[r[0]].append((r[k],r[2]))
        print(('tokens','tables','truncated')[k-3],conditional(groups.values()))
    print('truncation,flag',Counter((r[5],r[2]) for r in data))


def score(folder):
    by=defaultdict(dict)
    for i,b in enumerate(plan(folder)):
        path=folder/'length-controls'/f'{i:02}.json'
        if not path.exists():
            continue
        answers=read(path,b)
        for p in b:
            t=p['table']
            guess=answers[t['id']]
            truth=p['truth']
            by[p['profile']][len(t['rows']),bool(truth)]=(guess==truth,
                bool(set(truth)&set(guess)),len(set(guess)-set(truth)),bool(guess))
    full=[p for p in by.values() if len(p)==4]
    print('completed profiles',len(full))
    if not full:
        return
    for bad in (False,True):
        for length in (6,36):
            cell=[p[length,bad] for p in full]
            print('length,planted,exact,found,extra rows,alert',length,bad,
                  *(sum(x[j] for x in cell) for j in range(4)))
        print('paired exact short/long',Counter((p[6,bad][0],p[36,bad][0]) for p in full))


if __name__=='__main__':
    folder=Path(sys.argv[1])
    report(cohort(folder))
    score(folder)
