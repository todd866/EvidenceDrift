"""Sensitivity of printed sex contrasts to bilateral correlation and scaling."""
from hashlib import sha256
from pathlib import Path
import re
import sys
import pymupdf
from scipy.stats import t

names=('width','height','depth','box_volume','recess','wall')

def read(path):
    assert sha256(path.read_bytes()).hexdigest()=='5c78a48814611d796906f64b96216405f23245ddff0972b758d8140425f4ce2e'
    with pymupdf.open(path) as doc:
        table=' '.join(doc[3].get_text().split()).split('Table (2):')[1]
        rows=[tuple(map(float,r)) for r in re.findall(
            r'Male ([\d.]+) ([\d.]+) [\d.]+\*? Female ([\d.]+) ([\d.]+)',table)]
        assert len(rows)==12
        assert 'Male 3.60 1.18 0.019* thickness in mm Female 3.16 0.82' in ' '.join(doc[4].get_text().split())
    return dict(zip(names,zip(rows[::2],rows[1::2])))

def gap(x):
    return x[0]-x[2]

def paired(pair,r):
    a,b=pair
    d=(gap(a)+gap(b))/2
    v=sum(a[i]**2+b[i]**2+2*r*a[i]*b[i] for i in (1,3))/120
    se=v**.5
    half=t.ppf(.975,58)*se
    return d,se,d-half,d+half,2*t.sf(abs(d)/se,58)

def threshold(pair):
    d,s,*_=paired(pair,0)
    full=paired(pair,1)[1]
    return ((d/t.ppf(.975,58))**2-s*s)/(full*full-s*s)

def bound(y,x,epsilon=0):
    # Bound common within-group slope via group-specific Cauchy inequalities.
    ratio=sum((y[i]+epsilon)*(x[i]+epsilon) for i in (1,3))/sum(
        (x[i]-epsilon)**2 for i in (1,3))
    return gap(y)-2*epsilon-(abs(gap(x))+2*epsilon)*ratio

def show(*v):
    return ' '.join(f'{x:.6f}' for x in v)

def report(data):
    print('independent sides p from Table 3 rounded values',
          show(2*t.sf(.44/((1.18**2+.82**2)/60)**.5,118)))
    print('measure gap correlation_at_p05 p for correlations 0 .25 .5 .75 1')
    for name,pair in data.items():
        print(name,show(paired(pair,0)[0],threshold(pair),
                        *(paired(pair,r)[4] for r in (0,.25,.5,.75,1))))
    print('wall r gap se lower upper p')
    for r in (0,.25,.5,.75,1):
        print(r,show(*paired(data['wall'],r)))
    print('single covariate, side, lower adjusted wall gap, conservative lower with rounding')
    for name in names[:-1]:
        for side,y,x in zip('RL',data['wall'],data[name]):
            print(name,side,show(bound(y,x),bound(y,x,.005)))
    print('depth and wall inputs: side M_mean M_sd F_mean F_sd')
    for name in ('depth','wall'):
        for side,x in zip('RL',data[name]):
            print(name,side,*x)

if __name__=='__main__':
    report(read(Path(sys.argv[1])))
