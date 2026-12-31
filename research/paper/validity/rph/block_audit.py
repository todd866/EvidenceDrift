"""Sharp conditional randomisation ranges given only binary arm totals."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import hashlib
import sys
from xml.etree import ElementTree as ET
from cap_screen import text
from scipy.stats import fisher_exact,chi2_contingency


def law(profile,size=4):
    if size<2 or size%2:
        raise ValueError('balanced blocks require positive even size')
    freq=Counter({0:1})
    for m in profile:
        if not 0<=m<=size:
            raise ValueError('bad block total')
        local={k:comb(m,k)*comb(size-m,size//2-k) for k in range(size//2+1)}
        nxt=Counter()
        for a,w in freq.items():
            for k,v in local.items():
                if v:
                    nxt[a+k]+=w*v
        freq=nxt
    return freq


def profiles(n,a,b,size=4):
    if n<=0 or not (0<=a<=n and 0<=b<=n) or size<2 or size%2 or (2*n)%size:
        raise ValueError('arm or allocation mismatch')
    for profile in combinations_with_replacement(range(size+1),2*n//size):
        if sum(profile)!=a+b:
            continue
        freq=law(profile,size)
        if freq[a]:
            mass=sum(freq.values())
            tail=sum(v for k,v in freq.items() if abs(2*k-a-b)>=abs(a-b))
            yield profile,F(tail,mass)


def bounds(n,a,b,size=4):
    vals=list(profiles(n,a,b,size))
    return len(vals),min(v for _,v in vals),max(v for _,v in vals)


def source(folder):
    f=folder/'PMC11279504.xml'
    if hashlib.sha256(f.read_bytes()).hexdigest()!='1f60d83b6ebdad3edc6e810c00de5a8f040330e30b66487954334d2d502ed70c':
        raise ValueError('source changed')
    d=ET.parse(f)
    if any(s not in text(d.find('body')) for s in (
        'block randomization of four','7 patients in the early VATS cohort',
        '3 patients in the conventional cohort with P = 0.003',
        '50 mL or less','The primary outcomes were measured')):
        raise ValueError('check design')
    tables=d.findall('.//table-wrap')
    if [text(c) for c in tables[0].find('.//tr') if text(c)][1:3]!=['Early VATS (n=10)','Conventional (n=10)']:
        raise ValueError('arm sizes')
    rows=[[text(c) for c in r if text(c)] for r in tables[3].findall('.//tr')]
    if [r[1:] for r in rows[1:3]]!=[['7 (70)','3 (30)']]*2 or rows[4][1:]!=['1','7']:
        raise ValueError(rows)
    abstract=text(d.find('.//abstract'))
    if '70% vs. 30%, P = 0.003' not in abstract or '0% vs. 30%, P = 0.105' not in abstract:
        raise ValueError('abstract discrepancy')


if __name__=='__main__':
    source(Path(sys.argv[1]))
    for a,b in [(7,3),(0,3),(1,4),(1,5),(1,6),(1,7),(0,4)]:
        table=[[a,10-a],[b,10-b]]
        count,lo,hi=bounds(10,a,b)
        print(a,b,count,lo,hi,float(lo),float(hi),
              fisher_exact(table).pvalue,chi2_contingency(table,correction=False).pvalue)
