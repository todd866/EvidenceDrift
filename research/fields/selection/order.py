"""Counterfactual changes to a descriptive ordering of placebo contrasts."""
from pathlib import Path
import sys
import hashlib
import openpyxl
from itertools import combinations

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'paper/validity'))
from turner import dl, extract

PAIR = ('des','309&317')
SPLIT = [('des','309'),('des','317')]
DRUGS = ['des','lev','vil','vor']


def estimates(data):
    return {d:dl([v for k,v in data.items() if k[0]==d])[:3] for d in DRUGS}


def rank(data):
    means = estimates(data)
    return sorted(means, key=lambda d:-means[d][0])


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    book = openpyxl.load_workbook(path,read_only=True,data_only=True)
    f,j = map(extract, book.worksheets[:2])
    assert (len(f),len(j)) == (29,23) and set(j)-set(f)=={PAIR}
    covered = set(j).difference({PAIR}).union(SPLIT)
    missing = set(f)-covered
    assert covered <= set(f) and len(missing)==5
    represented = {k:f[k] for k in sorted(covered)}
    pair = dl([f[k] for k in SPLIT])
    assert pair[3] == 0
    print('FDA pair g, 95% interval, journal g and SE',pair[:3], j[PAIR])
    joined = {k:v for k,v in represented.items() if k not in SPLIT}
    joined[PAIR] = pair[0], (pair[2]-pair[1]) / 3.92
    for label,data in [('FDA',f),('covered',represented),('joined',joined),
                       ('pair-only', {**joined,PAIR:j[PAIR]}),
                       ('journal',j),('restore-pair',{**j,PAIR:joined[PAIR]})]:
        vals = estimates(data)
        print(label, *[f'{d}={vals[d][0]:.6f}' for d in rank(data)])
    for d,(g,l,h) in estimates(j).items():
        print('journal interval',d,round(l,4),round(h,4))
    # Keep the same publication units, or restore one absent FDA trial.
    changes = []
    for k in sorted(set(j)|missing):
        v = joined[k] if k in j else f[k]
        new = rank({**j,k:v})
        if new[0] != rank(j)[0]:
            changes.append((k,new[0]))
            print("changed",k,new,estimates({**j,k:v})["des"][0])
    print('changes of leader among 28 single replacements or additions',changes)
    assert changes == [(('des','223'),'lev'), (PAIR,'lev')]
    assert rank(j) == ['des','lev','vor','vil']
    assert rank({**j,PAIR:joined[PAIR]}) == ['lev','vor','vil','des']
    # Same as journal except the pair is restored as two distinct estimates.
    split = {k:v for k,v in j.items() if k != PAIR}
    split.update({k:f[k] for k in SPLIT})
    print('split restoration', rank(split), estimates(split)['des'][0])
    for a,b in combinations(DRUGS,2):
        if (rank(f).index(a)<rank(f).index(b)) != (rank(j).index(a)<rank(j).index(b)):
            print('reversed',a,b)


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
