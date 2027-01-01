"""One simulated ancestry history, two summaries. Distances in Morgans."""
import sys
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from ustdate import read,count,score

CUT=.002
D=np.arange(20,10001)*1e-5

def fraction(f,y,o,cut):
    # From a share of total length to a share of tract starts above cut.
    a=f*y*np.exp(-y*cut)
    b=(1-f)*o*np.exp(-o*cut)
    return a/(a+b)

def expected(f,y,o,d=D,affine=True):
    v=f*np.exp(-y*d)+(1-f)*np.exp(-o*d)
    if affine:v-=v.mean()
    def cost(rate):
        a=np.exp(-rate*d)
        if affine:a-=a.mean()
        return -(a@v)**2/(a@a)
    return minimize_scalar(cost,bounds=(2,350),method='bounded').x

def rate(f,y,o):
    w=fraction(f,y,o,CUT)
    return 1/(w/y+(1-w)/o)

def overlap(lengths,d):
    # Sum over segments of max(L-d,0) at all separations on a sorted grid.
    n=np.searchsorted(d,lengths)
    counts=np.bincount(n,minlength=len(d)+1)
    sizes=np.bincount(n,weights=lengths,minlength=len(d)+1)
    return (np.cumsum(sizes[::-1])[:-1][::-1]-
            d*np.cumsum(counts[::-1])[:-1][::-1])

def fitgrid(curves,d):
    rates=np.arange(2,351)
    basis=np.exp(-rates[:,None]*d)
    basis-=basis.mean(axis=1,keepdims=True)
    basis/=np.linalg.norm(basis,axis=1,keepdims=True)
    proj=curves@basis.T
    # Do positive contributions at the reported rates reduce squared error?
    two=np.exp(-np.array([21.8,206.])[:,None]*d)
    two-=two.mean(axis=1,keepdims=True)
    coef=(curves@two.T)@np.linalg.inv(two@two.T)
    better=(coef>0).all(axis=1)&(((curves@two.T)*coef).sum(axis=1)>proj.max(axis=1)**2)
    return rates[proj.argmax(axis=1)],better

def break_up(rng,lens,h):
    if not h:return lens
    cuts=rng.poisson(h*lens)
    if not cuts.sum():return lens
    ends=np.cumsum(lens)
    pos=np.repeat(ends-lens,cuts)+rng.random(cuts.sum())*np.repeat(lens,cuts)
    return np.diff(np.sort(np.r_[0.,ends,pos]))

def run(rng,y,o,f,rep=4000,breaks=(0,10,40)):
    # Choose the initial count for 125 expected retained segments.
    p=fraction(f,y,o,0)
    n=round(125/(p*np.exp(-y*CUT)+(1-p)*np.exp(-o*CUT)))
    d=D[::10]
    curves=np.empty((rep,len(d)))
    summaries=np.empty((rep,len(breaks),3))
    for j in range(rep):
        lens=rng.exponential(size=n)/np.where(rng.random(n)<p,y,o)
        curves[j]=overlap(lens,d)
        for k,h in enumerate(breaks):
            obs=break_up(rng,lens,h)
            obs=obs[obs>CUT]
            r=1/(obs.mean()-CUT)
            gain=np.nan
            if 95<=r<=130:
                w=(1/r-1/206)/(1/21.8-1/206)
                gain=score((obs-CUT)[None,:],w,21.8,206)[0]
            summaries[j,k]=len(obs),r,gain
    return fitgrid(curves,d),summaries

def split_rate(f,y,o,h):
    return rate(f,y+h,o+h)

def wide(pair,better,n,r,gain):
    return int(((pair>=75)&(pair<=105)&(r>=95)&(r<=130)&(n>=95)&(n<=160)&better&(gain<=1.65)).sum())

def report(path):
    pulses,segments=read(path)
    rates=[s[3] for s in segments]
    print('observed range (counts and single rates)',min(count(s[2],s[3]) for s in segments),
          max(count(s[2],s[3]) for s in segments),min(rates),max(rates))
    for single,y,o,_ in pulses:
        print('target pair rate / y / o',single,y,o)
        for label,d,affine in [('main',D,True),('no constant',D,False),('aligned cutoff',D[D>=CUT],True)]:
            f=brentq(lambda z:expected(z,y,o,d,affine)-single,0,1)
            print(label,'recent length %, retained count %, implied segment rate',
                  *np.round([100*f,100*fraction(f,y,o,CUT),rate(f,y,o)],3))
        for r in [min(rates),max(rates)]:
            f=brentq(lambda z:rate(z,y,o)-r,0,1)
            print('match segment',r,'length %, pair rate',*np.round([100*f,expected(f,y,o)],3))
    single,y,o,_=pulses[1]
    f=brentq(lambda z:expected(z,y,o)-single,0,1)
    rng=np.random.default_rng(20270102)
    print('scenario / added breaks / pair q10 median q90 / segment q10 median q90 / median count / pair in range / both rates / both and count / also pair improves / also fixed segment gain <=1.65 / wide')
    for label,a,b,w in [('pair matched',y,o,f),('segment matched',y,o,brentq(lambda z:rate(z,y,o)-110,0,1)),
                        ('single 92',92,92,0),('single 110',110,110,0)]:
        (pair,better),s=run(rng,a,b,w)
        inside=(pair>=87)&(pair<=92)
        for k,h in enumerate([0,10,40]):
            n,r,gain=s[:,k].T
            both=inside&(r>=min(rates))&(r<=max(rates))
            joint=both&(n>=111)&(n<=140)
            print(label,h,*np.round(np.quantile(pair,[.1,.5,.9]),1),
                  *np.round(np.quantile(r,[.1,.5,.9]),1),np.median(n),
                  int(inside.sum()),int(both.sum()),int(joint.sum()),int((joint&better).sum()),int((joint&better&(gain<=1.65)).sum()),wide(pair,better,n,r,gain))

    print('match 110 after added breaks / length % / expected pair rate / pair median / both rates / both and count / also pair improves / also fixed gain <=1.65 / wide')
    for h in (0,10,20,40,60,80):
        w=brentq(lambda z:split_rate(z,y,o,h)-110,0,1)
        (pair,better),s=run(rng,y,o,w,breaks=(h,))
        n,r,gain=s[:,0].T
        both=(pair>=87)&(pair<=92)&(r>=min(rates))&(r<=max(rates))
        joint=both&(n>=111)&(n<=140)
        print(h,round(100*w,2),round(expected(w,y,o),2),np.median(pair),int(both.sum()),int(joint.sum()),
              int((joint&better).sum()),int((joint&better&(gain<=1.65)).sum()),wide(pair,better,n,r,gain))

if __name__=='__main__':report(sys.argv[1])
