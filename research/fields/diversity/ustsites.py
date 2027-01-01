"""Simulated ancestry on public genetic coordinates. No observed genotypes."""
import ctypes as ct
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from ustpair import fraction,overlap,fitgrid,CUT

D=np.arange(20,10001)*1e-5

class Panel:
    def __init__(self,pos,lib):
        self.pos=np.ascontiguousarray(pos,dtype='float64')
        assert np.all(np.diff(self.pos)>=0)
        self.fn=ct.CDLL(str(Path(lib).resolve())).moments
        ar=np.ctypeslib.ndpointer
        self.fn.argtypes=[ct.c_int,ar(np.float64,1),ar(np.uint8,1)]+[ar(np.int32,1)]*3
        self.fn.restype=None
        self.n=self.sums(np.ones(len(pos),dtype=np.uint8))[0]
    def sums(self,g):
        assert len(g)==len(self.pos)
        out=np.zeros((3,10001),np.int32)
        self.fn(len(g),self.pos,np.ascontiguousarray(g,dtype=np.uint8),*out)
        return out[:,19:10000].astype(float)
    def cov(self,g):
        a,b,ab=self.sums(g)
        assert self.n.min()>=2
        return (ab-a*b/self.n)/(self.n-1)

def layout(path):
    assert sha256(Path(path).read_bytes()).hexdigest()=='69ee05922afa442640cba4ff9a6fece61c8273af64385caeb55ab2e86b15fa77'
    c,z=np.loadtxt(path,usecols=[1,2],unpack=True)
    counts=np.bincount(c.astype(int))[1:]
    assert len(counts)==22 and sum(counts)==221482
    # Embed each chromosome in a separate interval for ancestry lookup.
    starts=np.r_[0,np.cumsum(counts)[:-1]]
    lengths=z[starts+counts-1]-z[starts]
    pos=z-np.repeat(z[starts],counts)+4*(c-1)
    return counts,lengths,pos

def ancestry(rng,lengths,y,o,f):
    p=fraction(f,y,o,0)
    # Stationary two-state renewal process with mixture of tract lengths.
    occupancy=.0242
    gap=(p/y+(1-p)/o)*(1-occupancy)/occupancy
    copies=[]
    lens=[]
    for _ in range(2):
        ends=[]
        for i,L in enumerate(lengths):
            active=rng.random()<occupancy
            x=0 if active else rng.exponential(gap)
            while x<L:
                rate=y if rng.random()<(f if active else p) else o
                stop=min(x+rng.exponential(1/rate),L)
                ends.extend((4*i+x,4*i+stop))
                lens.append(stop-x)
                x=stop+rng.exponential(gap)
                active=False
        copies.append(np.array(ends))
    return copies,np.array(lens)

def dosage(copies,pos):
    return sum(np.searchsorted(edges,pos,side='right')%2 for edges in copies)

def calls(dose,u,hit=.6,bg=.01):
    return (u[0]<np.where(dose>0,hit,bg)).astype('uint8')+(u[1]<np.where(dose==2,hit,bg))

def report(path,lib,reps=100):
    counts,lengths,pos=layout(path)
    rng=np.random.default_rng(20270103)
    # Independent random positions with equal density per Morgan.
    uniform=np.sort(rng.uniform(0,lengths.sum(),len(pos)))
    which=np.searchsorted(lengths.cumsum(),uniform)
    uniform=4*which+uniform-np.r_[0,lengths.cumsum()][which]
    idx=np.sort(rng.choice(len(pos),78055,replace=False))
    # Select one random marker per occupied 0.002 cM cell, then thin.
    aux=np.random.default_rng(42)
    shuffled=aux.permutation(len(pos))
    _,i=np.unique(np.floor(pos[shuffled]*50000),return_index=True)
    spread=np.sort(aux.choice(shuffled[i],len(idx),replace=False))
    balanced=Panel(pos[spread],lib)
    print("occupied cells at 0.002 cM",len(i))
    full=Panel(pos,lib)
    thin=Panel(pos[idx],lib)
    equal=Panel(uniform,lib)
    print('markers / total span M / pairs in window / min and max pairs per bin')
    for panel in [full,thin,equal,balanced]:
        print(len(panel.pos),round(lengths.sum(),4),int(panel.n.sum()),int(panel.n.min()),int(panel.n.max()))
    for label,y,o,f in [('single',110,110,0),('two',21.8,206,.31023)]:
        curves=[]
        seg=[]
        for _ in range(reps):
            copies,lens=ancestry(rng,lengths,y,o,f)
            kept=lens[lens>CUT]
            seg.append((len(kept),1/(kept.mean()-CUT)))
            g=dosage(copies,pos)
            u=rng.random((2,len(pos)))
            x=calls(g,u)
            rand=2*rng.binomial(1,x/2)
            curves.append([overlap(lens,D),full.cov(g),equal.cov(dosage(copies,uniform)),
                           full.cov(x),thin.cov(x[idx]),full.cov(rand),full.cov(calls(g,u,.3,.02)),balanced.cov(x[spread])])
        print(label,'replicates',reps,'segment n and rate q10 median q90')
        print(np.round(np.quantile(seg,[.1,.5,.9],axis=0),2))
        print('method / pair q10 median q90 / median abs change vs span / >=20 change / two rates better / median abs change vs full noisy / median abs change vs uniform exact')
        rates,better=fitgrid(np.vstack(curves),D)
        rates=rates.reshape(reps,-1)
        better=better.reshape(reps,-1)
        for k,name in enumerate(['span','map exact','uniform exact','map noisy','subset noisy','random allele','weak markers','spread noisy']):
            r=rates[:,k]
            change=abs(r-rates[:,0])
            print(name,*np.round(np.quantile(r,[.1,.5,.9]),2),np.median(change),
                  int(sum(change>=20)),int(sum(better[:,k])),np.median(abs(r-rates[:,3])),np.median(abs(r-rates[:,2])))
        print('column / segment rate minus pair date >=12, >=27, <=-12 / median absolute gap')
        for k,r in enumerate(rates.T):
            gap=np.array(seg)[:,1]-r
            print(k,int(sum(gap>=12)),int(sum(gap>=27)),int(sum(gap<=-12)),round(np.median(abs(gap)),2))
        for ref in (0,2):
            diffs=abs(rates-rates[:,ref,None])
            print('closer to',ref,'than random subset / ties / farther',
                  *[int(np.sum(op(diffs[:,7],diffs[:,4]))) for op in (np.less,np.equal,np.greater)])
        print("correlation of full and random subset errors versus uniform",
              round(np.corrcoef(rates[:,3]-rates[:,2],rates[:,4]-rates[:,2])[0,1],3))

if __name__=='__main__':report(*sys.argv[1:])
