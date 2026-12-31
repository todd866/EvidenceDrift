"""Conditional compatibility of reported counts, means, SDs and t intervals."""
from functools import cache
from hashlib import sha256
from math import sqrt
from fractions import Fraction as F
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile
from scipy.stats import t


def rows(folder):
    source=folder/'copter-mmc1.docx'
    if sha256(source.read_bytes()).hexdigest()!='705ae898f1f6553a3679da25e55a204c3d85029bf5fa8077afea58714865c905':
        raise ValueError('review supplement version')
    with zipfile.ZipFile(source) as z:
        root=ET.fromstring(z.read('word/document.xml'))
    label=None
    for tr in root.findall('.//{*}tbl')[2].findall('{*}tr')[2:]:
        row=[''.join(c.itertext()).strip() for c in tr.findall('{*}tc')]
        row=[v for v in row if v]
        if len(row)==10:
            label=row.pop(0)
        phase,n,median,mean,upper,lower,sd,lo,hi=row
        if label in ('rKI Nurse','rKI Physician','Questions'):
            yield label,phase,(int(n),float(mean),float(sd),float(lower),float(upper))


@cache
def critical(n):
    return float(t.ppf(.975,n-1))


def fits(value,printed):
    return abs(value-printed)<=.005000001


def candidates(N,mean,sd,low,high):
    # Necessary integer moment conditions. No claim of a unique microdataset.
    for n in range(2,N+1):
        for s in range(int(n*(mean-.005))-1,int(n*(mean+.005))+2):
            if not fits(s/n,mean):
                continue
            base=s*s/n
            for q in range(int(base+(n-1)*(sd-.005)**2)-1,int(base+(n-1)*(sd+.005)**2)+2):
                if q<base or (q-s)%2:
                    continue
                sigma=sqrt((q-base)/(n-1))
                h=critical(n)*sigma/sqrt(n)
                if fits(sigma,sd) and fits(s/n-h,low) and fits(s/n+h,high):
                    yield n,s,q


def crosscheck(N,mean,sd,low,high):
    # Interval width alone. Rounding intervals may touch.
    h=critical(N)/sqrt(N)
    return 2*(sd-.005)*h <= high-low+.010000001 and 2*(sd+.005)*h >= high-low-.010000001


def all_case_mean(N,candidates,fill):
    return [F(s+(N-n)*fill,N) for n,s,_ in candidates]


def run(folder):
    data={(k,p):r for k,p,r in rows(folder)}
    if len(data)!=18:
        raise ValueError('unexpected phase structure')
    for k in ['rKI Nurse','rKI Physician']:
        group=[r for (label,_),r in data.items() if label==k]
        ns=[sorted({n for n,_,_ in candidates(*r)}) for r in group]
        print(k,ns,'full N t width',sum(crosscheck(*r) for r in group))
        for fill in (0,3,4,5,6,7,10):
            a,b=(all_case_mean(r[0],list(candidates(*r)),fill) for r in (group[0],group[-1]))
            print(k,fill,round(float(min(b)-max(a)),4),round(float(max(b)-min(a)),4))
    a,b=(data['Questions',p][1] for p in ('Baseline','Final'))
    print('question reduction range',100*(1-(b+.005)/(a-.005)),100*(1-(b-.005)/(a+.005)))


if __name__=='__main__':
    run(Path(sys.argv[1]))


def histogram(n,s,q,minimum,median,maximum):
    """Find integer score frequencies respecting extrema, moments and median."""
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    scores=np.arange(minimum,maximum+1)
    lower=np.zeros(len(scores))
    lower[0]=lower[-1]=1
    constraints=[LinearConstraint(np.array([scores**0,scores,scores**2]),[n,s,q],[n,s,q])]
    # For an even sample consider every possible central pair.
    for left in range(minimum if n%2==0 else median,median+1):
        right=2*median-left
        if right>maximum:
            continue
        tests=list(constraints)
        for rank,value in [((n+1)//2,left),(n//2+1,right)]:
            tests.extend([LinearConstraint((scores<value).astype(float),0,rank-1),
                          LinearConstraint((scores<=value).astype(float),rank,n)])
        result=milp(np.zeros(len(scores)),integrality=1,bounds=Bounds(lower,n),
                    constraints=tests)
        if result.success:
            counts=tuple(int(round(v)) for v in result.x)
            if not valid_hist(counts,minimum,median,maximum,n,s,q):
                raise ArithmeticError('solver witness does not validate')
            return counts
        if result.status!=2:
            raise ArithmeticError(result.message)
    return None


def valid_hist(counts,minimum,median,maximum,n,s,q):
    if len(counts)!=maximum-minimum+1 or min(counts)<0 or not counts[0] or not counts[-1]:
        return False
    if [sum(i**p*c for i,c in enumerate(counts,minimum)) for p in range(3)]!=[n,s,q]:
        return False
    def order(k):
        total=0
        for i,c in enumerate(counts,minimum):
            total+=c
            if total>=k:
                return i
    return order((n+1)//2)+order(n//2+1)==2*median
