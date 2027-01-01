"""Cross-check two ancestry clocks on the same ancient genome."""
from pathlib import Path
from hashlib import sha256
import re,sys
import pymupdf
import numpy as np
from negev import curve,calibrate,compare,CHAR,BONE

def read(path):
    assert sha256(Path(path).read_bytes()).hexdigest()=='613e6e466fd12bb215b51a431697e7d063d3ae1b0e4676902bd57023432a83c7'
    with pymupdf.open(path) as doc:
        a,b=[' '.join(doc[i].get_text().split()) for i in [106,109]]
    pulses=[]
    for mode in ('random allele','full genotype'):
        t=a.split('Ust’-Ishim ('+mode+') ')[1].split()
        pulses.append(tuple(float(t[j]) for j in (0,2,4,6)))
    segments=[]
    for s in b.split('Ust’-Ishim ')[1:]:
        t=s.split()
        ll,rate,ll2=map(float,t[2:5])
        stat,p=map(float,t[11:13])
        assert abs(stat-2*(ll2-ll))<.021
        segments.append((t[0],t[1],ll,rate,stat,p))
    assert len(segments)==6
    return pulses,segments

def count(ll,r):
    n=round(ll/(np.log(r)-1))
    assert n*(np.log(r-.005)-1)<=ll+.005 and n*(np.log(r+.005)-1)>=ll-.005
    return n

def weight(r,young,old):
    return (1/r-1/old)/(1/young-1/old)

def score(x,w,y,o):
    # Compare one fixed mixture to the best single exponential in each replicate.
    r=1/x.mean(axis=1)
    mix=np.logaddexp(np.log(w*y)-y*x,np.log((1-w)*o)-o*x)
    return 2*(mix.sum(axis=1)-x.shape[1]*(np.log(r)-1))

def simulate(rng,n,r,y,o,w,kind,reps=10000):
    z=rng.exponential(size=(reps,n))
    if kind=='one':
        x=z/r
    else:
        x=z/np.where(rng.random((reps,n))<w,y,o)
    return score(x,w,y,o)

def report(path,cal):
    pulses,segments=read(path)
    c=curve(cal)
    age,sd,km=BONE['Ust-Ishim']
    print('independent pooled SD',round(1/np.hypot(1/1300,1/1400),2))
    print('covariance single, recent, early, reported LRT column')
    for row in pulses: print(*row)
    print('net offset / SD / median and equal-tail 95.4% BP / median + 29 years per generation for 21.8, 91.7, 206, 331 / % travel windows from 7736 at 50,100 km per 25 years')
    source=calibrate(c,*CHAR['7736'])
    for off in (0,500,1000,2000):
        for error in (sd,1300):
            x=calibrate(c,age-off,error)
            mid,lo,hi=np.searchsorted(x.cumsum(),[.5,.023,.977])
            print(off,error,mid,lo,hi,*[round(mid+29*g) for g in (pulses[1][1],pulses[1][0],pulses[1][2],331)],
                  *[round(100*compare(source,x,lag)[0],2) for lag in (km//2,km//4)])
    rng=np.random.default_rng(20270101)
    print('map, penalty, count, rate, reported gain x2, p / recent rate, older rate, matched recent fraction / median fixed gain x2, count <= reported + .02 of 10000 (mixture), count > reported + .02 (single)')
    for mp,pen,ll,r,stat,p in segments:
        n=count(ll,r)
        for _,y,o,_ in pulses:
            w=weight(r,y,o)
            scores=simulate(rng,n,r,y,o,w,'two')
            single=simulate(rng,n,r,y,o,w,'one')
            print(mp,pen,n,r,stat,p,y,o,round(w,5),round(np.median(scores),2),
                  int(sum(scores<=stat+.02)),int(sum(single>stat+.02)))

    print('full genotype dates, additive rate / min-max matched recent weight, median fixed gain, fraction below reported + .02')
    for add in [0,10,20,40,60,80]:
        results=[]
        for mp,pen,ll,r,stat,p in segments:
            n=count(ll,r)
            y,o=pulses[1][1]+add,pulses[1][2]+add
            w=weight(r,y,o)
            scores=simulate(rng,n,r,y,o,w,'two')
            results.append((w,np.median(scores),np.mean(scores<=stat+.02)))
        print(add,*[(round(float(min(x)),4),round(float(max(x)),4)) for x in zip(*results)])

if __name__=='__main__':report(*sys.argv[1:])
