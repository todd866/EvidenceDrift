"""Standardise EPIGEN Table 2. Missing cells are handled explicitly."""
from itertools import product
from math import log2, acos, sqrt
import sys
from labelmap import tables, info, subset, SITES


def normal(row):
    s = sum(row)
    if not s:
        raise ValueError('unsupported quartile')
    return tuple(x/s for x in row)


def entropy(row):
    return -sum(v*log2(v) for v in row if v)


def average(rows):
    return tuple(sum(v)/len(rows) for v in zip(*rows,strict=True))


def balanced(rows):
    return entropy(average(rows))-sum(map(entropy,rows))/len(rows)


def bounds(known,missing):
    # Chain-rule lower bound, attained at the mean of observed rows.
    low = len(known)/(len(known)+missing)*balanced(known)
    vertices = [(1,0,0),(0,1,0),(0,0,1)]
    high = max(balanced([*known,*tail]) for tail in product(vertices,repeat=missing))
    return low,high


def angle(pair):
    return 2*acos(min(1,sum(sqrt(a*b) for a,b in zip(*pair))))


def counts(d,s):
    return [[d[s,k,q] for k in range(3)] for q in range(4)]


def metrics(d,s):
    c = counts(d,s)
    supported = [normal(r) for r in c if sum(r)]
    top = list(map(normal,c[2:]))
    out = {'observed':info(subset(d,s),1,2),
           'Q3-Q4 equal':balanced(top),
           'Fisher-Rao radians':angle(top),
           'Q3-Q4 total variation':sum(abs(a-b) for a,b in zip(*top))/2}
    out['all equal min'],out['all equal max'] = bounds(supported,4-len(supported))
    if s==2:
        out['Q1 Q2 free min'],out['Q1 Q2 free max'] = bounds(top,2)
        for i,k in enumerate(('White','pardo','Black')):
            trial = [tuple(int(j==i) for j in range(3)),*top]
            out['Q2 '+k+' min'],out['Q2 '+k+' max'] = bounds(trial,1)
    return out


def report(path):
    ds = list(tables(path))
    for s,name in enumerate(SITES):
        print(name)
        for q in range(4):
            sizes = [sum(counts(d,s)[q]) for d in ds]
            print('Q%d N %d-%d'%(q+1,min(sizes),max(sizes)))
        outcomes = [metrics(d,s) for d in ds]
        for k in outcomes[0]:
            a = [o[k] for o in outcomes]
            print('%s %.6f %.6f'%(k,min(a),max(a)))


if __name__ == '__main__':
    report(sys.argv[1])
