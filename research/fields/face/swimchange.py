"""Published aggregate data only. Standard library, no participant records."""
from pathlib import Path
from hashlib import sha256
import re
import sys
from statistics import NormalDist

pins={'5764834':'880455a9ff6e55428b2f26f15687242109a53df56962976e2beb75b8257ee07b',
      '5819466':'18bba355707f6c8687b87ff7356d29be2a3f1c9624a08fc5a2110051c3ece607'}

def read(root,key):
    b=(root/key).read_bytes()
    assert sha256(b).hexdigest()==pins[key]
    return b.decode().replace('−','-')

def row(text,name):
    x=[s.split('\t') for s in text.splitlines() if s.startswith(name+'\t')]
    assert len(x)==1
    return x[0]

def estimate(s):
    return tuple(map(float,s.split(' ± ')))

def tipping(ns,nc,rs,rc,ms,mc,missing_swimmer=0):
    return ((rs*ms+(ns-rs)*missing_swimmer)*nc/ns-rc*mc)/(nc-rc)

def interval(x,se,years=2,z=1.96):
    return years*x,years*(x-z*se),years*(x+z*se)

def changes(line):
    values=[int(round(float(s)*1000)) for s in re.findall(r'(\d+\.\d+)±',line)]
    assert len(values)==6
    a,b,c=[values[i+3]-values[i] for i in range(3)]
    return a,b,c,b-a,a-c

def run(root):
    m=read(root,'5764834')
    assert 'excluding the skull' in m
    r=row(m,'High-impact activities (h/wk)')
    a,b=[estimate(s)[0] for s in r[1:3]]
    counts=list(map(int,re.findall(r'high-impact activities \(n = (\d+)\)',m)))
    assert counts==[116,80] and '128 swimmers, and 106 non-athletes' in m
    print('control missing mean to erase high-impact difference if missing swimmers average zero; printed and rounding-favourable')
    print(*(round(tipping(128,106,*counts,a-e,b+e),5) for e in (0,.05)))
    for k in ('Whole set (1) (n = 195)','Matched set (2) (n = 70)'):
        _,label,x,y,p,*_=row(m,k)
        assert label=='Total body'
        print(k,'adjusted baseline difference g, p',round(estimate(x)[0]-estimate(y)[0],2),p)
    model=m.split('Table 3 Predictive Models')[1]
    print('annual conditional time coefficients control swimmer; two-year difference, normal 95% limits, smallest symmetric margin for 90% interval')
    for col,name in [(1,'subtotal'),(4,'hip')]:
        time=estimate(row(model,'Time')[col])[0]
        x,se=estimate(row(model,'Swim status by time')[col])
        margin=max(map(abs,interval(x,se,z=NormalDist().inv_cdf(.95))[1:]))
        print(name,*[round(v,5) for v in (time,time+x,*interval(x,se),margin)])
    x,se=estimate(row(model,'Swim status by time')[1])
    weight=estimate(row(model,'Weight (kg)')[1])[0]
    print('weight change contrast kg to offset two-year coefficient',round(-2*x/weight,6))
    other=read(root,'5819466')
    assert 'Whole body – head' in other
    table=other.split('TABLE 2 Baseline')[1].split('Radius\tpQCT')[0]
    print('adjusted eight-month changes mg/cm2: swim-only plus-sport controls plus-minus-only only-minus-controls')
    for key in ('TROCH','NECK','LSP','SUBT','ARMS','LEGS'):
        line,=[s for s in table.splitlines() if key+' (g/cm2)' in s]
        print(key,*changes(line))
if __name__=='__main__':
    run(Path(sys.argv[1]))
