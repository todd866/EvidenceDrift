"""Exact three-arm probability ordering for trial 37. Table 3, IM/oral/VS."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, prod
from birth import trials, fit, relative

ALLOC=(60,60,60)
USED=(59,60,58)
PREG=(23,22,17)
# percentages in hundredths
ROWS={'pregnancy':(PREG,(3833,3666,2833),466),
      'abortion':((2,2,1),(869,909,588),487),
      'birth':((18,17,16),(3000,2833,2666),367)}


def compatible(k,p,limit):
    return [n for n in range(max(1,k),limit+1)
            if -n<=2*(10000*k-p*n)<2*n]


def tests(x,n):
    if len(n)!=3 or len(x)!=3 or any(not 0<=k<=m or m<=0 for k,m in zip(x,n)):
        raise ValueError('invalid arm')
    s,N=sum(x),sum(n)
    if s==0 or s==N:
        raise ValueError('constant outcome')
    # Pearson chi squared on two degrees of freedom
    chi=sum(F((k*N-m*s)**2,m*s*(N-s)) for k,m in zip(x,n))
    weight=prod(comb(m,k) for k,m in zip(x,n))
    total=tail=0
    for a in range(min(n[0],s)+1):
        for b in range(max(0,s-a-n[2]),min(n[1],s-a)+1):
            w=comb(n[0],a)*comb(n[1],b)*comb(n[2],s-a-b)
            total+=w
            if w<=weight:
                tail+=w
    if total!=comb(N,s):
        raise ArithmeticError('conditional mass')
    return exp(-float(chi)/2),F(tail,total)


def scenarios(label):
    x,p,reported=ROWS[label]
    ns=list(product(*(range(a,b+1) for a,b in zip(USED,ALLOC))))
    if label!='pregnancy':
        ns.append(PREG)
    return [(n,v,tuple(abs(a-F(reported,1000))<F(1,2000) for a in v))
            for n in ns for v in [tests(x,n)]]


def network():
    for k,n in product(range(186,190),(ALLOC,USED)):
        d=trials(k)
        if d[37]!=list(zip((0,3,5),ROWS['birth'][0],ALLOC)):
            raise ValueError('crosswalk')
        d[37]=list(zip((0,3,5),ROWS['birth'][0],n))
        b,C,_,_=fit(d,'DL')
        yield k,n,relative(b,C,5,0),relative(b,C,3,0)


if __name__=='__main__':
    for label,(x,p,reported) in ROWS.items():
        print(label,[compatible(k,r,60) for k,r in zip(x,p)])
        for n,v,hit in scenarios(label):
            print(n,*[round(float(a),6) for a in v],hit)
    for k,n,vs,oral in network():
        print(k,n,vs.round(6),oral.round(6))
