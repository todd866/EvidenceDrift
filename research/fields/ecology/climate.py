"""Reanalyse published occupation-level summaries without distributing site data."""
import csv
from collections import defaultdict, Counter
from math import erfc, sqrt
from decimal import Decimal
from itertools import product
from pathlib import Path
from statistics import mean
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def read(root):
    with ZipFile(root/'cl.docx') as f:
        doc = ET.fromstring(f.read('word/document.xml'))
    tables = [[[ ''.join(c.itertext()) for c in r.findall('{*}tc')]
               for r in t.findall('{*}tr')] for t in doc.findall('.//{*}tbl')]
    with open(root/'ages.csv',encoding='utf-8-sig') as f:
        ages = list(csv.DictReader(f))
    aliases = [('Benzú','Benzu'),('Goda Buticha','Goda Butchia'),('Kisese','Kiese')]
    groups = defaultdict(list)
    mismatches = []
    for a,b in zip(ages,tables[0][1:],strict=True):
        name = b[0]
        for x,y in aliases:
            name = name.replace(x,y)
        assert name==a['OCCUPATION_LAYER']
        if b[1]!=a['REGION'][0]:
            mismatches.append(name)
        key = a['REGION'],a['SITE'],round(Decimal(a['MIN_AGE']))
        groups[key].append((tuple(Decimal(v) for v in b[2:7]),a))
    assert mismatches==['Contrebandiers_5c']
    return groups,[int(row[1]) for row in tables[1][1:]]


def wins(x,y):
    # Number of half-points to East. Equal printed values could hide either order.
    return 2 if x>y else int(x==y)


def pvalue(u,values,m,n):
    # Two-sided, continuity and tie corrected large-sample approximation.
    ties = sum(k**3-k for k in Counter(values).values())
    sd = sqrt(m*n/12*(m+n+1-ties/((m+n)*(m+n-1))))
    return erfc(max(0,abs(u-m*n/2)-.5)/(sd*sqrt(2)))


def evaluate(g,j,reported):
    regions = [[(s,list(dict.fromkeys(v[j] for v,a in group)))
                for (reg,s,_),group in g.items() if reg==region] for region in ('East','North')]
    e,n = regions
    pairs = [(x,y,s) for _,x in e for s,y in n]
    total = sum(wins(x[0],y[0]) for x,y,_ in pairs)
    ties = sum(x[0]==y[0] for x,y,_ in pairs)
    # Increasing any eastern value cannot lower U. Northern values reverse the order.
    small = sum(wins(min(x),max(y)) for x,y,_ in pairs)
    large = sum(wins(max(x),min(y)) for x,y,_ in pairs)
    fixed = [wins(x[0],y[0]) for x,y,s in pairs if s!='Bizmoune']
    capacity = len(pairs)-len(fixed)
    if j==3:
        values = [x[0] for _,x in e+n]
        print('Rain seasonality approximate p for S2, S1',
              *(round(pvalue(u,values,len(e),len(n)),4) for u in [reported,total/2]))
    def interval(val,delta):
        return (val-delta)/2,(val+delta)/2
    print(j,'S2',reported,'S1',total/2,'rounding',interval(total,ties),
          'reorder',(small/2,large/2),'replace',(sum(fixed)/2,sum(fixed)/2+capacity),
          'S2 worst',(max(0,reported-capacity),min(len(pairs),reported+capacity)))


def weight(g):
    e,n = [[(s,v) for (region,s,_),values in g.items()
            for v,a in values[:1] if region==r] for r in ('East','North')]
    buckets = defaultdict(list)
    for (a,x),(b,y) in product(e,n):
        buckets[a,b].append([wins(i,k)/2 for i,k in zip(x,y)])
    print('Rows/sites',len(e),len(set(s for s,_ in e)),len(n),len(set(s for s,_ in n)))
    print('Row and site-pair proportions')
    for j in range(5):
        print(j,round(mean(v[j] for vs in buckets.values() for v in vs),4),
              round(mean(mean(v[j] for v in vs) for vs in buckets.values()),4))


def main(root):
    g,r = read(root)
    assert len(g)==165
    print('Groups with alternative climate vectors',
          sum(len(set(v for v,a in group))>1 for group in g.values()))
    print('Unique site and exact interval',len({(s,Decimal(a['MIN_AGE']),Decimal(a['MAX_AGE']))
          for (_,s,_),group in g.items() for _,a in group}))
    for j,reported in enumerate(r):
        evaluate(g,j,reported)
    weight(g)
    across = {k:v for k,v in g.items() if float(v[0][1]['MIN_AGE'])<=105 and
              float(v[0][1]['MAX_AGE'])>=95}
    weight(across)
    mid = {k:v for k,v in g.items() if 95<=float(v[0][1]['MID_AGE'])<=105}
    weight(mid)
    print('Eastern midpoint sites', sorted({s for reg,s,_ in mid if reg=='East'}))


if __name__=='__main__':
    main(Path(sys.argv[1]))
