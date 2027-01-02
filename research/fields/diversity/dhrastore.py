"""Dhra' Structure 4. Dates, occupancy scenarios and conditional space."""
import math
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from bahraage import calibrate

AGES=np.arange(9500,13501)
DATES=[(9913,59),(9835,65)]


def samples(root):
    x,y,s=np.loadtxt(root/'intcal20.14c',delimiter=',',usecols=(0,1,2),encoding='latin1').T
    assert np.all(np.diff(x)<0) and x[-1]<AGES.min()<AGES.max()<x[0]
    curve=tuple(np.interp(AGES,x[::-1],col[::-1]) for col in (y,s))
    return [calibrate(d,curve) for d in DATES]


def interval(p,x):
    return x[np.searchsorted(np.cumsum(p),[.025,.5,.975])]


def gap(p,q,beam_offset=0,upper_offset=0):
    # Positive if the event depositing the beam is older.
    x=np.arange(1-len(q),len(p))-beam_offset+upper_offset
    return x,np.correlate(p,q,'full')


def overlap(span,life,n=4,pairs=0):
    # Continuous independent uniform starts with room to finish.
    free=max(0,span-n*life)/(span-life)
    pair=(span-2*life)/(span-life)
    # Condition on disjointness within each of up to two separate pairs.
    assert 0<=pairs<=n//2 and (pairs==0 or pair>0)
    return 1-free**n/pair**(2*pairs)


def volume(diameter,depth,slope=7):
    # Level fill, depth measured at the downhill edge. Integrate above a disk.
    r=diameter/2
    k=math.tan(math.radians(slope))
    center=depth-r*k
    if depth<=0:
        return 0.
    if center>=r*k:
        return math.pi*r*r*center
    x=center/k
    chord=math.sqrt(r*r-x*x)
    return center*(r*r*math.acos(-x/r)+x*chord)+2*k*chord**3/3


def main(root,chart):
    p,q=samples(root)
    for d,dist in zip(DATES,[p,q]):
        print('date, central 95 with median cal BP',*d,*interval(dist,AGES))
    for a,b in [(0,0),(50,0),(100,0),(0,100)]:
        x,w=gap(p,q,a,b)
        ok=x>=0
        order=w[ok].sum()
        print('offsets, ordered mass, gap quantiles, ordered fraction <=50',a,b,
              round(order,5),*interval(w[ok]/order,x[ok]),round(w[(x<=50)&ok].sum()/order,5))
    for span in (125,250,500):
        for life in (5,10,20,30,50):
            print('window life mean concurrent minimum peak P(any overlap) 0/1/2 sequential pairs',
                  span,life,4*life/span,math.ceil(4*life/span),*[round(overlap(span,life,pairs=j),6) for j in range(3)])
    for d in (2.,2.4,2.8):
        for h in (.2,.4,.6):
            print('inside diameter, low-edge fill, litres, flat litres',d,h,
                  round(1000*volume(d,h)),round(1000*volume(d,h,0)))
    fig,ax=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    for dist,label in [(p,'Burned beam'),(q,'Overlying charcoal')]:
        ax[0].plot(AGES,100*dist,label=label)
    ax[0].set(xlim=(11900,10700),xlabel='Calendar years before 1950',ylabel='Probability per year (%)',
              title='Structure 4 sample dates')
    t=np.arange(1,51)
    for span in [125,250,500]:
        ax[1].plot(t,[100*overlap(span,u) for u in t],label=f'{span} years')
    ax[1].set(xlabel='Years of use per store',ylabel='Chance any two overlap (%)',
              title='Four random starts in a fixed window')
    for a in ax:
        a.legend(frameon=False)
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
