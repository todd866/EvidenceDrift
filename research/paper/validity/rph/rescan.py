"""Study-level sensitivity analysis for a change in outcome ascertainment."""
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


@dataclass(frozen=True)
class Screen:
    n: int
    tested: int
    positive: int

    def __post_init__(self):
        if not 0 <= self.positive <= self.tested <= self.n or not self.n:
            raise ValueError('inconsistent screen')

    def cap(self, selected=False):
        missing=self.n-self.tested
        if not selected or self.tested==0:
            return missing
        return min(missing, self.positive*missing//self.tested)

    def rate(self,hidden=0):
        if not 0 <= hidden <= self.cap():
            raise ValueError('outside missing group')
        return F(self.positive+hidden,self.n)


def bounds(a,b,selected=False):
    return b.rate()-a.rate(a.cap(selected)), b.rate(b.cap(selected))-a.rate()


def fisher(a,b,only_tested):
    n,m=(s.tested if only_tested else s.n for s in (a,b))
    if min(n,m)==0:
        raise ValueError('empty comparison')
    k=a.positive+b.positive
    def ways(i):
        return comb(n,i)*comb(m,k-i)
    obs=ways(a.positive)
    return F(sum(w for i in range(max(0,k-m),min(k,n)+1) if (w:=ways(i))<=obs),
             comb(n+m,k))


def read(root):
    xml=(root/'PMC12557746.1.xml').read_bytes()
    if sha256(xml).hexdigest()!='ed3bb6a7997daa515ceb70850baf5de2701404f238a3dda5b02615b9203cfb36':
        raise ValueError('review new source version')
    table=ET.fromstring(xml).findall('.//table-wrap')[2]
    def text(c):
        return ' '.join(''.join(c.itertext()).split())
    head=[text(c) for c in table.findall('.//thead/tr')[-1]]
    sizes=[int(c.split('n=')[1].split(')')[0]) for c in head[1:3]]
    rows={text(tr[0]):[text(c) for c in tr[1:]] for tr in table.findall('.//tbody/tr')}
    # Two items occupy the same cell. Repeat imaging is the first.
    repeat,=[v for k,v in rows.items() if k.startswith('Repeat CT head scans')]
    positive=rows['Worsening repeat head CT, n (%)']
    if positive[-1]!='0.7' or repeat[:2]!=['56 (90)1 (2)','46 (56)1 (1)']:
        raise ValueError('unexpected table')
    return tuple(Screen(n,int(t.split()[0]),int(p.split()[0]))
                 for n,t,p in zip(sizes,repeat[:2],positive[:2],strict=True))


if __name__=='__main__':
    a,b=read(Path(sys.argv[1]))
    print('rescan',a,b)
    for flag in (False,True):
        print('rescan tested denominator',flag,float(fisher(a,b,flag)))
        print('rescan selected',flag, [100*float(x) for x in bounds(a,b,flag)])
    print('rescan selected completions',[(h,100*float(b.rate(h)-a.rate())) for h in range(b.cap(True)+1)])
