"""Exploratory synthesis. Input directory with PMC article XML and review Fig 3."""
import sys
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as ET
from itertools import product
import numpy as np
from scipy.stats import t, chi2_contingency
from scipy.optimize import brentq

root = Path(sys.argv[1])
def read(name, digest):
    raw = (root/name).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(name)
    return raw

read('S2056472419000280_fig3.jpg','5a8ce93390dcfd7809c906f24e011833ed655c37d38812b587a03f6438a7b3d7')
# Manual Fig 3 transcription: compulsory events and denominators, plan then control.
first = [(15,79,16,77),(10,80,21,80),(49,267,56,280)]
dutch = (27,138,21,73)
lay = (21,75,40,93)
def rows(name, digest, idx):
    a = ET.fromstring(read(name,digest))
    return [[' '.join(''.join(c.itertext()).split()) for c in tr]
            for tr in list(a.iter('table-wrap'))[idx].iter('tr')]

fr = rows('daip.xml','852980d9eb1c1a4c47db75fc6b57d027bc26cb47cbf2013b46e66f276a4fa479',2)
daip = tuple(int(x.split()[0]) if i%2==0 else int(x.split('= ')[1][:-1])
             for i,x in enumerate([fr[3][1],fr[1][0],fr[3][2],fr[1][1]]))
assert daip == (53,196,79,198)
nl = rows('ruch.xml','7c51379eefc5d171e59f66fea766473199b30794b627401d97bd5f4994596027',2)
r = [row for row in nl if row[0].startswith('No (%) patients')]
counts = [[int(c.split()[0]) for c in row[1:4]] for row in r[:4]]
assert counts == [[33,24,33],[16,14,12],[12,7,14],[11,7,19]]
# For each possible number with emergency AND court admissions, require
# a feasible split of the voluntary group between compulsory and voluntary-only.
def possible(total, vol, emer, court):
    return {u for u in range(max(emer,court),min(total,emer+court)+1)
            if 0 <= u+vol-total <= min(u,vol)}
a,b,c = [possible(*col) for col in zip(*counts)]
plans = {x+y for x,y in product(a,b)}
print('Dutch bounds',min(plans),max(plans),min(c),max(c))
stat = chi2_contingency([[57,82],[33,40]], correction=False)[0]
print('any admission Pearson',stat,'V',np.sqrt(stat/212),'printed',r[0][-2:])

def pool(studies):
    x,n,y,m = np.array(studies,dtype=float).T
    z = np.log((x/n)/(y/m))
    v = 1/x-1/n+1/y-1/m
    df = len(z)-1
    def q(tau2):
        w = 1/(v+tau2)
        return w @ (z-np.average(z,weights=w))**2
    tau2 = 0 if q(0)<=df else brentq(lambda h:q(h)-df,0,100)
    w = 1/(v+tau2)
    mu = np.average(z,weights=w)
    se = np.sqrt(max(1,q(tau2)/df)/sum(w))
    return np.exp(mu + np.array([0,-1.96,1.96,-t.ppf(.975,df),t.ppf(.975,df)])*se)

for name,other in [('2019',first+[lay]),('2019 no Lay',first),
                   ('with France',first+[lay,daip]),('with France no Lay',first+[daip])]:
    print(name,'RR, normal, modified HK',pool(other+[dutch]).round(4))
    variants = np.array([pool(other+[(x,139,y,73)]) for x,y in product(plans,c)])
    print('range',variants.min(axis=0).round(4),variants.max(axis=0).round(4))
