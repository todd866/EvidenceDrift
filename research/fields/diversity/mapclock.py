"""Simulate segment length errors under two GRCh38 genetic maps."""
from hashlib import sha256
from pathlib import Path
import sys
import tarfile
import numpy as np

FILES = {
    'HapMapII': '497512ed1c0f8a40e9aa13696049a9f8c3cb062e898921cfd7d85ce9d14c4baa',
    'DeCodeSexAveraged': '431feece641a720021b1834b97867cbc9842617a11aff6cdd4138af4ac910459'
}
SHAPES = np.array([2,2.4,2.9,4,6,10,20,50,100])
CUT = .002  # Morgans


def load(root, key):
    path = root/(key+'_GRCh38.tar.gz')
    if sha256(path.read_bytes()).hexdigest() != FILES[key]:
        raise ValueError(key)
    result = []
    with tarfile.open(path) as source:
        for i in range(1,23):
            f = source.extractfile(f'genetic_map_Hg38_chr{i}.txt')
            bp, rate = np.loadtxt(f, skiprows=1, usecols=(1,2), unpack=True)
            if np.any(np.diff(bp)<=0) or np.any(rate<0):
                raise ValueError((key,i))
            morgans = np.r_[0,np.cumsum(np.diff(bp)*rate[:-1]/1e8)]
            result.append((bp,morgans))
    return result


def normalized(a,b):
    # Match each chromosome's total genetic length over common physical support.
    out = []
    for (x,u),(y,v) in zip(a,b,strict=True):
        span = [max(x[0],y[0]),min(x[-1],y[-1])]
        ratio = np.diff(np.interp(span,x,u))[0]/np.diff(np.interp(span,y,v))[0]
        out.append((y,v*ratio))
    return out


def simulate(a,b,rng,n=400000,mean=80,margin=.16):
    ranges = []
    for (x,u),(y,v) in zip(a,b,strict=True):
        low,high = np.interp([max(x[0],y[0]),min(x[-1],y[-1])],x,u)
        ranges.append((low,high-margin))
    weights = np.diff(ranges).ravel()
    counts = rng.multinomial(n,weights/weights.sum())
    pairs = []
    for ((x,u),(y,v),(lo,hi),m) in zip(a,b,ranges,counts,strict=True):
        start = rng.uniform(lo,hi,m)
        length = rng.exponential(1/mean,m)
        ok = length < margin
        points = np.stack((start[ok],start[ok]+length[ok]))
        physical = np.interp(points,u,x)
        measured = np.interp(physical,y,v)
        pairs.append(np.column_stack((length[ok],measured[1]-measured[0])))
    return rng.permutation(np.concatenate(pairs))


def fit(x,cut=CUT):
    """Rows are independent samples of excess length above the cutoff."""
    avg = x.mean(axis=1)
    null = -x.shape[1]*(1+np.log(avg))
    best = null.copy()
    shape = np.full(len(avg),np.inf)
    time = 1/avg
    for k in SHAPES:
        # Positive scale s=k/t+cut. Score zero at mean[x/(s+x)]=1/(k+2).
        s = avg*k
        for _ in range(7):
            frac = x/(x+s[:,None])
            slope = (frac*(1-frac)).mean(axis=1)
            s *= np.exp((frac.mean(axis=1)-1/(k+2))/slope)
        if np.any(s<=cut):
            raise ValueError('scale boundary')
        ll = x.shape[1]*np.log((k+1)/s)-(k+2)*np.log1p(x/s[:,None]).sum(axis=1)
        improve = ll>best
        time[improve] = k/(s[improve]-cut)
        shape[improve] = k
        best = np.maximum(best,ll)
    return best-null,shape,time


def report(label,values,n,cut=CUT):
    v = values[values>cut]-cut
    x = v[:(len(v)//n)*n].reshape(-1,n)
    gain,k,t = fit(x,cut)
    print(f'{label} cut={100*cut:.1f} n={n} batches={len(x)} pulse={np.median(1/x.mean(axis=1)):.2f} fit={np.median(t):.2f} '
          f'gain95={np.quantile(gain,.95):.3f} gain>=2.5/4.65/9.3={sum(gain>=2.5)}/{sum(gain>=4.65)}/{sum(gain>=9.3)} k<=2.9={sum(k<=2.9)}')


def main(root):
    a,b = [load(root,key) for key in FILES]
    rng = np.random.default_rng(97013)
    for name,p,q in [('HapMap-to-deCODE',a,b),('deCODE-to-HapMap',b,a)]:
        state = rng.bit_generator.state
        true,other = simulate(p,q,rng).T
        rng.bit_generator.state = state
        check,local = simulate(p,normalized(p,q),rng).T
        np.testing.assert_array_equal(true,check)
        print(name,len(true),'retained true/other/both',sum(true>CUT),sum(other>CUT),sum((true>CUT)&(other>CUT)))
        for target in (other,local):
            ratio = target[true>CUT]/true[true>CUT]
            print('multiplier 5/50/95%, CV',*(f'{x:.4f}' for x in np.quantile(ratio,[.05,.5,.95])),f'{np.std(ratio)/np.mean(ratio):.4f}')
        for n in (240,270):
            report('matched',true,n)
            report('swapped',other,n)
        report('normalized',local,240)
        report('swapped',other,240,.005)
        report('swapped',other,240,.01)
    for k,t in [(2.4,79),(2.9,81)]:
        ages = rng.gamma(k+1,t/k,400000)
        lengths = rng.exponential(1/ages)
        report(f'extended k={k}',lengths,240)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
