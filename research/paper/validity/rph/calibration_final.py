"""Require a complete, matched run and independently check each answer key."""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from calibration import plan, read


def key(t):
    n=t['N']
    out=[]
    for i,(a,p) in enumerate(t['rows'],1):
        v=Fraction(str(p))*10
        if v.denominator!=1 or not 0<a<n:
            raise ValueError('profile format')
        if not (2*v-1)*n <= 2000*a < (2*v+1)*n:
            out.append(i)
    return out


def verify(folder):
    panels=plan(folder)
    if len(panels)!=16:
        raise ValueError('incomplete design')
    profiles=defaultdict(dict)
    ids=set()
    scores=Counter()
    for i,batch in enumerate(panels):
        path=folder/'length-controls'/f'{i:02}.json'
        answers=read(path,batch)
        raw=path.with_suffix('.raw').read_text().strip()
        if json.loads(raw.removeprefix('```json').removeprefix('```').removesuffix('```').strip())!=json.loads(path.read_text())['answer']:
            raise ValueError('response mismatch')
        cells=Counter()
        for p in batch:
            t=p['table']
            truth=key(t)
            if truth!=p['truth'] or t['id'] in ids:
                raise ValueError('invalid key or repeated ID')
            ids.add(t['id'])
            cell=len(t['rows']),bool(truth)
            cells[cell]+=1
            profiles[p['profile']][cell]=(t['N'],t['rows'])
            got=answers[t['id']]
            scores[cell]+=int(got==truth)
            scores['missed']+=len(set(truth)-set(got))
            scores['extra']+=len(set(got)-set(truth))
        if cells!=Counter({(n,b):2 for n in (6,36) for b in (False,True)}):
            raise ValueError('unbalanced')
    if len(profiles)!=32:
        raise ValueError('profile count')
    for p in profiles.values():
        for b in (False,True):
            n,rows=p[36,b]
            if p[6,b]!=(n,rows[:6]):
                raise ValueError('unpaired length')
        clean,changed=p[36,False],p[36,True]
        if (clean[0]!=changed[0] or [a for a,x in clean[1]]!=[a for a,x in changed[1]]
                or sum(x!=y for x,y in zip(clean[1],changed[1]))!=1):
            raise ValueError('unpaired change')
    return scores


if __name__=='__main__':
    print(verify(Path(sys.argv[1])))
