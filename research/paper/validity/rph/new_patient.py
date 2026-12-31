"""Compare ordering rules against later public outcomes. No clinic identities emitted."""
import csv,hashlib,sys
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import numpy as np
from clinic_order import parse,load,AGES

HASH={2020:'98809335915d0b95e71f79dfda83eaca675302fc491c3f31a4e6010a82e20e56',2022:'884cd4330c2801555a33fdd3102c109e3e47112f96bb9d857923776e26cdb8da',2021:'38e00f27ee861f85d762aaa95aab66414dde9c09aa88aad8bf1f4498189b03de',
      2023:'89da14d40527cce214a2eb69aadfb0408995ee6e22abe38f5710e10094bb90e0'}


def read(root,y):
    if y==2022:
        return {age:rows for (f,age),rows in load(root,y).items() if f=='F009'}
    return read_four(root,y)


def read_four(root,y):
    path=root/f'np{y}.csv'
    if hashlib.sha256(path.read_bytes()).hexdigest()!=HASH[y]:
        raise ValueError('snapshot changed')
    out=defaultdict(lambda:defaultdict(dict))
    with path.open() as stream:
        for r in csv.DictReader(stream):
            if r['clinicid']=='9999':
                continue
            rec=out[r['breakout'].replace('–','-')][r['locationabbr'],r['clinicid']]
            if r['questionid'] in rec or r['filterid']!='F009':
                raise ValueError('duplicate or wrong scope')
            rec[r['questionid']]=parse(r['data_value'])
    if set(out)!=set(AGES) or any(set(r)!={'Q011','Q019','Q025','Q027'}
                                    for g in out.values() for r in g.values()):
        raise ValueError('bad coverage')
    return out


def valid(v,zero):
    return v is not None and (v>0 or zero)


def discordant(g,gap,zero):
    eligible=[k for k,r in g.items() if all(valid(r[q],zero) for q in ('Q011','Q019'))]
    for i,j in combinations(sorted(eligible),2):
        x=g[i]['Q011']-g[j]['Q011']
        y=g[i]['Q019']-g[j]['Q019']
        if x*y<0 and min(abs(x),abs(y))>=gap:
            yield (i,j) if x>0 else (j,i)


def uncertainty(blocks):
    if len(blocks)<10:
        return ('',)*4
    n=np.array([len(b) for b in blocks])
    s=np.array([sum(b) for b in blocks])
    idx=np.random.default_rng(2023).integers(len(n),size=(10000,len(n)))
    boot=s[idx].sum(axis=1)/n[idx].sum(axis=1)/10
    drop=(s.sum()-s)/(n.sum()-n)/10
    return tuple(round(float(x),3) for x in (*np.percentile(boot,[2.5,97.5]),drop.min(),drop.max()))


def evaluate(edges,target,q,zero,local):
    states=defaultdict(list)
    eligible=0
    for i,j in edges:
        if local and i[0]!=j[0]:
            continue
        eligible+=1
        a,b=target.get(i,{}).get(q),target.get(j,{}).get(q)
        if valid(a,zero) and valid(b,zero):
            states[i[0] if local else 'all'].append(a-b)
    vals=[v for s in states.values() for v in s]
    n=len(vals)
    return (eligible,n,len(states) if local else '',sum(v>0 for v in vals),
            vals.count(0),sum(v<0 for v in vals),round(sum(vals)/n/10,3) if n else '',
            *uncertainty(list(states.values())))


def report(root,out):
    target=read(root,2023)
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow('year age gap zero local target eligible observed states wins ties losses mean lo hi drop_min drop_max'.split())
    for year in (2022,2021):
        source=read(root,year)
        for age in AGES:
            for gap in (1,50):
                for zero in (False,True):
                    edges=list(discordant(source[age],gap,zero))
                    for local in (True,False):
                        for q in ('Q025','Q027','Q019'):
                            writer.writerow((year,age,gap,int(zero),int(local),q,
                                             *evaluate(edges,target[age],q,zero,local)))


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.stdout)
