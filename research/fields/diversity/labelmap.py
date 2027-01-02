"""Reconstruct compatible EPIGEN Table 2 counts, with no individual data."""
from collections import Counter
from decimal import Decimal
from itertools import product
from math import log2
import sys
import xml.etree.ElementTree as ET

SITES = ('Pelotas','Bambui','Salvador')


def compatible(n,values):
    choices = []
    for value in values:
        tenths = int(10*Decimal(value))
        choices.append([i for i in range(n+1) if abs(2000*i-2*tenths*n)<=n])
    return [v for v in product(*choices) if sum(v)==n]


def tables(path):
    doc = ET.parse(path)
    rows = [[''.join(c.itertext()).strip() for c in r]
            for r in doc.find(".//table-wrap[@id='t2']").iter('tr')]
    if [r[0].split()[0] for r in rows if '(' in r[0] and not r[0].startswith('Mixed')] != list(SITES):
        raise ValueError('check site order')
    entries = [r for r in rows if r[1].isdigit()]
    if [r[0].split()[0] for r in entries] != ['White','Mixed','Black']*3:
        raise ValueError('check label order')
    for counts in product(*(compatible(int(r[1]),r[2:6]) for r in entries)):
        yield {(i//3,i%3,j):n for i,row in enumerate(counts) for j,n in enumerate(row)}


def entropy(d,axes):
    bins = Counter()
    for key,n in d.items():
        bins[tuple(key[i] for i in axes)] += n
    total = sum(bins.values())
    return sum(-n/total*log2(n/total) for n in bins.values() if n)


def info(d,x,y,given=()):
    return (entropy(d,(*given,x))+entropy(d,(*given,y))
            -entropy(d,given)-entropy(d,(*given,x,y)))


def subset(d,site):
    return {k:n for k,n in d.items() if k[0]==site}


def highest(d):
    return [sum(n for (s,l,q),n in d.items() if l==i and q==3) for i in range(3)]


def metrics(d):
    out = {'I(label;quartile)':info(d,1,2),
           'I(label;quartile|site)':info(d,1,2,(0,)),
           'I(label;site|quartile)':info(d,1,0,(2,))}
    for s,name in enumerate(SITES):
        local = subset(d,s)
        top = highest(local)
        out[name+' I(label;quartile)'] = info(local,1,2)
        out[name+' Q4 N'] = sum(top)
        for i,k in enumerate(('White','Pardo','Black')):
            out[name+' '+k+' N in Q4'] = top[i]
            out[name+' '+k+' % of Q4'] = 100*top[i]/sum(top)
    return out


def report(path):
    ds = list(tables(path))
    print('N',sum(ds[0].values()),'compatible tables',len(ds))
    balanced = [d for d in ds if all(sum(n for k,n in d.items() if k[2]==q) in (1462,1463)
                                     for q in range(4))]
    print('also nearly equal quartile counts',len(balanced))
    ms = list(map(metrics,ds))
    for k in ms[0]:
        vals = [m[k] for m in ms]
        print('%s %.5f %.5f'%(k,min(vals),max(vals)))


if __name__ == '__main__':
    report(sys.argv[1])
