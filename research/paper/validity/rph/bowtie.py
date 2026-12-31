"""Search field sets on Lean-generated paths. No probability on scenarios."""
import sys
from itertools import combinations
from pathlib import Path

INPUTS='change visible observed imaged acknowledged handover fallback responsive other linked documented'.split()
CHART=('imaged','chartRecognition','chartOutcome')
# Nested relaxations. Perfect downstream capture, no competing outcome and no
# fallback are assumptions at stage zero, not empirical claims.
FIXED={'visible':1,'observed':1,'acknowledged':1,'handover':1,'documented':1,
       'linked':1,'fallback':0,'responsive':1,'other':0}
STAGES=[('ideal',()),('recognition',('visible','observed','acknowledged','handover')),
        ('records',('documented','linked')),('recovery',('fallback','other')),
        ('response',('responsive',))]
TARGETS=('missed','pathway','adverse','scanBenefit','transferBenefit')
# Measurements on the realised path. Acknowledgement of an absent scan,
# hypothetical responses and untriggered escalation are unavailable.
FIELDS=('reference','exam','signal','review','transfer','rescue','endpoint','competing')


def observe(p):
    signal=p['change'] and p['visible'] and p['observed']
    read=p['imaged'] and p['acknowledged']
    concern=signal or (read and p['change'])
    return dict(reference=p['change'],exam=p['observed'],signal=int(signal),
                review=int(read),transfer=int(concern and p['handover']),
                rescue=int(p['missed'] and p['fallback']),endpoint=p['adverse'],
                competing=p['other'])


def load(path):
    lines=Path(path).read_text().splitlines()
    keys=lines[0].split()
    if keys!=INPUTS+list(CHART[1:])+list(TARGETS)+list(FIELDS):
        raise ValueError('schema changed')
    rows=[dict(zip(keys,map(int,line.split()),strict=True)) for line in lines[1:]]
    if len(rows)!=2048 or len({tuple(p[k] for k in INPUTS) for p in rows})!=2048:
        raise ValueError('incomplete scenario space')
    if any(set(p.values())-{0,1} for p in rows):
        raise ValueError('nonbinary scenario')
    if any(any(p[k]!=v for k,v in observe(p).items()) for p in rows):
        raise ValueError('observation mismatch')
    return rows


def stages(rows):
    fixed=FIXED.copy()
    for name,release in STAGES:
        for key in release:
            del fixed[key]
        yield name,[p for p in rows if all(p[k]==v for k,v in fixed.items())]


def collision(records,mask):
    seen={}
    for chart,bits,target,index in records:
        key=chart,bits&mask
        if key in seen and seen[key][0]!=target:
            return seen[key][1],index
        seen[key]=target,index
    return None


def solve(rows,target,fields=FIELDS,chart=CHART):
    records=[]
    for i,p in enumerate(rows):
        values=p
        bits=sum(values[k]<<j for j,k in enumerate(fields))
        records.append((tuple(p[k] for k in chart),bits,p[target],i))
    witness=collision(records,(1<<len(fields))-1)
    if witness is not None:
        return [],witness
    for size in range(len(fields)+1):
        answers=[]
        for subset in combinations(range(len(fields)),size):
            if collision(records,sum(1<<j for j in subset)) is None:
                answers.append(tuple(fields[j] for j in subset))
        if answers:
            return answers,None
    raise AssertionError('full measurement check failed')


if __name__=='__main__':
    for stage,rows in stages(load(sys.argv[1])):
        for target in TARGETS:
            sets,w=solve(rows,target)
            print(stage,len(rows),target,sets if sets else ('unresolved',w))
