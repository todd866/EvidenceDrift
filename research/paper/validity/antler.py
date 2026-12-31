"""ANTLER summary checks. Input from HTA 25(69) and PLOS ONE 18:e0280997."""
from fractions import Fraction as F
from math import sqrt, exp, log
from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET

def kappa(a,b,c,d):
    n=a+b+c+d
    expected=F((a+b)*(a+c)+(c+d)*(b+d),n*n)
    value=(F(a+d,n)-expected)/(1-expected)
    assert value==1-F(n*(b+c),(a+b)*(b+d)+(a+c)*(c+d))
    return value

def wilson(x,n):
    p=x/n
    z=1.959963984540054
    a=1+z*z/n
    b=p+z*z/(2*n)
    h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return (b-h)/a,(b+h)/a

def rd(x,n,y,m):
    a,b=x/n,y/m
    la,ua=wilson(x,n)
    lb,ub=wilson(y,m)
    return a-b,a-b-sqrt((a-la)**2+(ub-b)**2),a-b+sqrt((ua-a)**2+(b-lb)**2)

def threshold(x,n,y,m):
    return max(0,x-y*n//m)

def check():
    assert sha256(Path('antler.pdf').read_bytes()).hexdigest()=='af2d36abebdc834cc61cfb61d9f64280a3858ec3184b329ba09eea40ff7ed1fd'
    xml=Path('antler.xml').read_bytes()
    assert sha256(xml).hexdigest()=='564f49a9ad8b5f9b04bd45509710a074a087ecf0ed1ada89e40e68501b8b92c8'
    def rows(i):
        t=list(ET.fromstring(xml).iter('table-wrap'))[i-1]
        return [[''.join(c.itertext()).strip() for c in r] for r in t.iter('tr')]
    values=[]
    print('Table 3: n reported calculated reported-minus-calculated')
    for row in rows(3)[1:]:
        if not row[1]:continue
        cells=list(map(int,row[1:5]))
        values.append(cells)
        k=kappa(*cells)
        listed=float(row[5].split()[0])
        print(row[0],sum(cells),listed,round(float(k),6),round(listed-float(k),6))
    assert values[0]==[301,15,18,62] and [sum(i) for i in zip(*values[2:4])]==values[0]
    print('observed agreement',363/396,'kappa',kappa(*values[0]))
    print('all integer overlaps yielding reported .84 with fixed margins',
          [d for d in range(78) if round(float(kappa(396-157+d,77-d,80-d,d)),2)==.84])
    pairs=[tuple(int(v.split('(')[0]) for v in r[-3:]) for r in rows(4)[-3:]]
    assert pairs==[(80,265,345),(62,37,99),(142,302,444)]
    odds=62*265/(37*80)
    print('worse given relapse, relapse given worse',62/99,62/142)
    print('OR and limits',odds,*[exp(log(odds)+s*1.96*sqrt(sum(1/n for n in (62,265,37,80)))) for s in (-1,1)])
    assert 37+112+83+8==240 and 41+111+77+9==238
    print('52 weeks, discontinuation minus maintenance RD Newcombe 95%',rd(135,240,92,238))
    for k in range(136):
        if rd(135-k,240,92,238)[1]<=0:break
    print('first includes zero',k,rd(135-k,240,92,238))
    print('removed maintenance events, minimum removed discontinuation events to reach nonpositive RD')
    for y in (0,5,10,20):
        print(y,threshold(135,240,92-y,238))
    print('SSRI only: 90 allocations of non-SSRI events using arm totals only')
    z=[(F(135-i,232)-F(92-j,229),threshold(135-i,232,92-j,229)) for i in range(9) for j in range(10)]
    print('range of point contrasts',float(min(z)[0]),float(max(z)[0]))
    print('reversal thresholds',min(t for _,t in z),max(t for _,t in z))
if __name__=='__main__':check()

def stricter():
    # One participant outside the second table. No arm or outcome assigned.
    possible=[(F(204-m,d)-F(m,477-d),m) for m in range(205) for d in (239,240)]
    lower=min(v for v,m in possible if m<=92)
    flip=min(m for v,m in possible if v<=0)
    print('secondary nested lower bound',float(lower),'maintenance minimum for reversal',flip)
    assert lower==F(112,240)-F(92,237) and flip==102
if __name__=='__main__':stricter()
