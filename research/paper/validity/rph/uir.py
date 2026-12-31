"""Can deletion alone reconcile a binary unadjusted OR and Wald interval?"""
from math import exp,log,sqrt,ceil,floor,erfc
import hashlib
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from cap_screen import text

SHA='208f11bb954f4b5d6d8395798687f899a55afda5d02563b386ffea828007d5ec'
# source table index, descriptive row, regression row (all zero based)
LINKS=((0,5,5),(0,6,6),(0,12,8),(0,13,9),(0,14,10),(2,19,14),(2,15,18),(2,16,19))


def estimates(cells,z=1.96):
    a,b,c,d=cells
    odds=a*d/(b*c)
    se=sqrt(1/a+1/b+1/c+1/d)
    return odds,odds*exp(-z*se),odds*exp(z*se),erfc(abs(log(odds)/se)/sqrt(2))


def reconcile(caps,reported,z=1.96):
    """Return largest compatible subtable. Expand rounding bins conservatively."""
    A,B,C,D=caps
    q,l,u=reported
    eps=.0005000001
    if min(caps)<1 or not 0<eps<l<q<u or z<=0:
        raise ValueError('requires positive cells and three-decimal estimates')
    vmin=(log((u-eps)/(l+eps))/(2*z))**2
    vmax=(log((u+eps)/(l-eps))/(2*z))**2
    best=None
    for a in range(1,A+1):
        for b in range(1,B+1):
            # Given q = a*d/(b*c), 1/c+1/d = (1+a/(q*b))/c.
            s=1/a+1/b
            if s+1/C+1/D>vmax+1e-12:
                continue
            lo=max(1,ceil((1+a/((q+eps)*b))/(vmax-s+1e-12)-1e-8))
            hi=C if vmin-s<=1e-12 else min(C,floor((1+a/((q-eps)*b))/(vmin-s-1e-12)+1e-8))
            for c in range(lo,hi+1):
                start=max(1,ceil((q-eps)*b*c/a-1e-8))
                stop=min(D,floor((q+eps)*b*c/a+1e-8))
                for d in range(stop,start-1,-1):
                    cells=a,b,c,d
                    if best and sum(cells)<=sum(best):
                        break
                    if all(abs(x-y)<=eps for x,y in zip(estimates(cells,z)[:3],reported,strict=True)):
                        best=cells
    return best


def extract(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=SHA:
        raise ValueError('source changed')
    tables=[[[text(c) for c in row] for row in t.findall('.//tr')]
            for t in ET.parse(path).findall('.//table-wrap')]
    if tables[3][0][1:4]!=['Unadjusted OR','95% CI','P-value']:
        raise ValueError('model labels')
    for t,i,j in LINKS:
        if tables[t][0][1:3]!=['Non-UIR (n=5,317)','UIR (n=212)']:
            raise ValueError('group sizes')
        row=tables[t][i]
        c,a,total=[int(x.split()[0].replace(',','')) for x in row[1:4]]
        if c+a!=total:
            raise ValueError(row)
        key,q,ci,p=tables[3][j][:4]
        if key!=row[0] and (row[0],key)!=('CVD','Cerebrovascular disease'):
            raise ValueError(key)
        yield key,(a,212-a,c,5317-c),tuple(map(float,[q,*ci.split('–')])),p


if __name__=='__main__':
    for key,cells,target,p in extract(Path(sys.argv[1])/'PMC11617833.xml'):
        print(key,cells,round(estimates(cells)[0],3),target[0],round(estimates(cells)[3],5),p,
              *[reconcile(cells,target,z) for z in (1.96,1.959963984540054)])


def variance_limits(caps,reported,z=1.959963984540054):
    """Smallest variance possible with deletion, largest allowed by CI rounding."""
    _,l,u=reported
    return sum(1/v for v in caps),(log((u+.0005)/(l-.0005))/(2*z))**2
