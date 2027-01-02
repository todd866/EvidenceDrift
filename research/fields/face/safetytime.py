"""Aggregate extraction and model sensitivity, no individual data."""
from math import sqrt,exp
import re
import sys
import xml.etree.ElementTree as ET


def text(t):
    return ''.join(t.itertext())


def rows(doc,key):
    return [[text(c) for c in r] for r in doc.find(f".//table-wrap[@id='{key}']").iter('tr')]


def threat(path):
    doc = ET.parse(path)
    records = [r for r in rows(doc,'T1')[1:] if 'threat' in r[5].lower()]
    para, = [text(p) for p in doc.iter('p') if 'threat exposure with pubertal timing (12 studies' in text(p)]
    if not all(t in para for t in ('21 effect sizes','36,194','−0.26','94.37')):
        raise ValueError('review changed')
    return records


def models(path):
    doc = ET.parse(path)
    tab = rows(doc,'pone.0155883.t002')
    i, = [k for k,r in enumerate(tab) if r[0]=='Felt safe in neighborhood']
    obs, = [r for r in tab if r[0]=='Observations']
    estimates = [(k,float(v.rstrip('*')),float(tab[i+1][k].strip('()')),
                  int(obs[k].replace(',',''))) for k,v in enumerate(tab[i][1:],1) if v]
    fig = text(doc.find(".//fig[@id='pone.0155883.g002']"))
    t = float(re.search(r't\(3,604\) = ([\d.]+),',fig)[1])
    counts = [int(x.replace(',','')) for x in re.findall(r'N = ([\d,]+) in (?:un)?safe',fig)]
    return estimates,t,counts


def months(b,se):
    return tuple(12*(b+k*se) for k in (0,-1.96,1.96))


def reverse(gap,sd):
    # Safe vs unsafe odds multiplier per additional year at menarche.
    return exp(gap/sd**2)


def report(c,a):
    records = threat(c)
    print('Table 1 threat rows, female only, Add Health, nominal sum')
    print(len(records),sum(r[4]=='Female only' for r in records),
          sum('Add Health' in r[1] for r in records),
          sum(int(r[2].replace(',','')) for r in records))
    print('First author, reported size, sex, metric')
    for r in records:
        print(r[0].split(',')[0].split(' et al.')[0],r[2],r[4],' '.join(r[7].split()))
    estimates,t,(u,s) = models(a)
    print('model N percent of first N months normal-95%')
    for k,b,se,n in estimates:
        print('%d %d %.1f %+.3f [%+.3f,%+.3f]' % (k,n,100*n/estimates[0][3],*months(b,se)))
    b = estimates[0][1]
    d = t*sqrt(1/u+1/s)
    print('unsafe safe t d implied pooled SD (years)',u,s,t,'%.4f %.4f'%(d,b/d))
    print('illustrative reverse OR per year %.4f'%reverse(b,b/d))


if __name__ == '__main__':
    report(*sys.argv[1:])
