"""Descriptive signal-to-noise screen. No post-selection p-values."""
from itertools import combinations, product
from math import hypot, sqrt, isclose
from pathlib import Path
import sys
from order import DRUGS, PAIR, SPLIT, dl, extract, hashlib, openpyxl
from order_space import choices


def summary(data, random):
    tau2 = dl(data)[3] if random else 0
    weights = [1/(s*s+tau2) for _,s in data]
    point = sum(g*w for (g,_),w in zip(data,weights))/sum(weights)
    se = 1/sqrt(sum(weights))
    if random:
        g, low, high, _ = dl(data)
        assert isclose(point,g) and isclose(se,(high-low)/3.92)
    return point,se


def z(x,y):
    return (x[0]-y[0])/hypot(x[1],y[1])


def policies(f,j):
    covered = (set(j)-{PAIR})|set(SPLIT)
    assert covered <= set(f) and len(f)==29 and len(covered)==24 and len(j)==23
    return {'journal':j, 'journal+missing':{**j,**{k:v for k,v in f.items() if k not in covered}},
            'representedFDA':{k:v for k,v in f.items() if k in covered}, 'FDA':f}


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    f,j = map(extract,openpyxl.load_workbook(path,read_only=True,data_only=True).worksheets[:2])
    for random in (True,False):
        print('DL' if random else 'fixed')
        grid = {d:[(summary(data,random),ids) for data,ids in choices(f,j,d)] for d in DRUGS}
        for name,table in policies(f,j).items():
            stats = {d:summary([v for k,v in table.items() if k[0]==d],random) for d in DRUGS}
            assert all(any(isclose(x[0],g) and isclose(x[1],s) for x,_ in grid[d])
                       for d,(g,s) in stats.items())
            strongest=max(combinations(stats,2),key=lambda pair:abs(z(stats[pair[0]],stats[pair[1]])))
            print(name,strongest,*sorted(stats,key=lambda d:-stats[d][0]),
                  round(max(abs(z(x,y)) for x,y in combinations(stats.values(),2)),4))
        crossing = set()
        for a,b in combinations(DRUGS,2):
            # Each pair is independent of report choices in the two omitted programmes.
            def contrasts():
                for (x,i),(y,k) in product(grid[a],grid[b]):
                    yield z(x,y),len(i)+len(k),i,k
            lo=min(contrasts())
            hi=max(contrasts())
            hits=[r for r in contrasts() if abs(r[0])>=1.96]
            witness=min(hits,key=lambda r:r[1],default=None)
            if hits:
                crossing.add((a,b))
                if random:
                    assert all('309&317' not in r[2] and {'245','246','247','248'} <= set(r[3]) for r in hits)
                    assert witness[1] == 4
                for idx,d in [(2,a),(3,b)]:
                    keep=set.intersection(*(set(r[idx]) for r in hits))
                    avoid=set(grid[d][-1][1]).difference(*(set(r[idx]) for r in hits))
                    print(d,'always switched',sorted(keep),'never switched',sorted(avoid))
            print(a,b,round(lo[0],5),round(hi[0],5),witness)
        expected = {('des','vil')} if random else {('des','vil'),('lev','vil')}
        assert crossing == expected


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
