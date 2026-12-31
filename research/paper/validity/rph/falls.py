"""PMID 42010909. Only aggregate margins are used."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from older import AGE, DEAD

FALL=(299,464,360)
REST=tuple(n-f for n,f in zip(AGE,FALL))
SCALE=6258727800
COEF=tuple(n*n*SCALE//(f*r) for n,f,r in zip(AGE,FALL,REST))


def read(folder):
    xml=(folder/'PMC13327555.1.xml').read_bytes()
    if sha256(xml).hexdigest()!='f53d828427fea7367e649dae87e60410a65ebe09895092a5f42441f79c91b73c':
        raise ValueError('check study revision')
    doc=ET.fromstring(xml)
    a,b=doc.findall('.//table-wrap')
    def row(tab,label):
        tr,=[tr for tr in tab.findall('.//tr') if ''.join(tr[0].itertext())==label]
        return tuple(int(''.join(c.itertext()).split()[0]) for c in tr[1:] if not ''.join(c.itertext()).startswith('<'))
    if (row(a,'Fall from standing')!=(1123,*FALL) or row(a,'Death')!=(430,*DEAD)
            or tuple(map(sum,zip(row(a,'Male'),row(a,'Female'))))!=(2549,*AGE)
            or row(b,'In‐hospital Mortality')!=(124,307)):
        raise ValueError('margins changed')
    if not any('Falls from standing accounted for 48.1% of fatalities (n = 207)' in
               ' '.join(''.join(p.itertext()).split()) for p in doc.findall('.//body//p')):
        raise ValueError('check death definition')


def score(x,deaths=DEAD):
    return sum(c*i-n*d*(SCALE//r) for c,i,n,d,r in zip(COEF,x,AGE,deaths,REST))


def reversals(x,deaths=DEAD):
    # Smallest permissible decline (proportion) needed to admit this table.
    rows=(x,tuple(d-i for d,i in zip(deaths,x)))
    return max([F(0)]+[F(a*m-b*n,n*m) for cells,sizes in zip(rows,(FALL,REST))
                        for a,b,n,m in zip(cells,cells[1:],sizes,sizes[1:]) if a*m>b*n])


def tables(deaths=DEAD,fall_deaths=207):
    for x in range(deaths[0]+1):
        for y in range(max(0,fall_deaths-x-deaths[2]),min(deaths[1],fall_deaths-x)+1):
            z=fall_deaths-x-y
            v=x,y,z
            if all(0<=i<=f and 0<=d-i<=r for i,d,f,r in zip(v,deaths,FALL,REST)):
                yield v


def report(deaths=DEAD,fall_deaths=207):
    vals=[(score(x,deaths),x,reversals(x,deaths)) for x in tables(deaths,fall_deaths)]
    mono=[v for v in vals if not v[2]]
    def limits(rows):
        return len(rows),[(float(F(100*s,SCALE*sum(AGE))),x) for s,x,_ in [min(rows),max(rows)]]
    gap,x=min((g,x) for s,x,g in vals if s>=0)
    first=[v for v in vals if 464*v[1][0]<=299*v[1][1]]
    return limits(vals),limits(mono),(float(100*gap),x),limits(first)


def queries(deaths=DEAD,fall_deaths=207):
    from disclosure import project
    from operator import itemgetter
    return project(tables(deaths,fall_deaths),lambda v:F(100*score(v,deaths),SCALE*sum(AGE)),
                   {i:itemgetter(i) for i in range(3)})


if __name__=='__main__':
    from disclosure import rank
    groups=queries()
    for key,width in rank(groups):
        print('falls query',key,float(width),[(k,v.sign) for k,v in sorted(groups[key].items())
              if k==0 or v.sign!=groups[key][k-1].sign])
    from scipy.stats import fisher_exact
    read(Path(sys.argv[1]))
    print('falls primary',report())
    for i in range(3):
        d=tuple(v+(j==i) for j,v in enumerate(DEAD))
        for k in (207,208):
            res=report(d,k)
            print('falls stress',d,k,res[1],res[3][1][1])
    for a,b in [(124,307),(123,307),(124,306)]:
        print('falls polytrauma',a,b,100*(a/562-b/1987),fisher_exact([[a,562-a],[b,1987-b]])[1])
