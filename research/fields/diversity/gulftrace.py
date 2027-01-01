"""Loss of shared locations versus independent losses per transaction."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage
from scipy.stats import binom
from gulfsill import terrain, spill


def exposure(root):
    z = terrain(root)
    reach = spill(z, (1440,2640), 1)
    y = 30-(np.arange(len(z))+.5)/240
    x = 48+(np.arange(z.shape[1])+.5)/240
    cell = (np.pi*6371/43200)**2*np.cos(np.radians(y))
    print('level, width, minimum height, band, ancient and still dry km2, dry fraction')
    shares = {}
    for h in [-19,-31,-45,-65,-75,-83,-85]:
        km = ndimage.distance_transform_edt(reach > h, sampling=(111.195/240,99.5/240))
        for width, rise in [(2,0),(10,0),(10,10),(25,0)]:
            for name, mask in [('Gulf',(x>=48.5)&(x<56.5)), ('outer',(x>=56.5)&(x<59.5))]:
                # Exclude narrow strips at the grid edges.
                ok = (z > h+rise) & (km <= width) & mask & ((y>=23.5)&(y<29.5))[:,None]
                total = cell @ ok.sum(axis=1)
                dry = cell @ ((z>0)&ok).sum(axis=1)
                shares[h,width,rise,name] = dry/total
                print(h,width,rise,name,round(total,1),round(dry,1),round(dry/total,6))
    return shares


def no_link(n, q, repeats, mark, leak=0):
    # A shared site must survive at both ends. Independent inland evidence
    # can also identify an exchange irrespective of endpoint survival.
    k = np.arange(n+1)
    return (binom.pmf(k,n,q) @ ((1-mark)**(repeats*(k*(k-1)//2)))) * (1-leak)**(repeats*n*(n-1)//2)


def ceiling(n, q, mark, leak, alpha=.05):
    if n < 2 or (leak==0 and (mark==0 or binom.cdf(1,n,q)>=alpha)):
        return None
    lo, hi = 0, 1
    while no_link(n,q,hi,mark,leak) >= alpha:
        lo, hi = hi, 2*hi
    while hi-lo>1:
        mid=(lo+hi)//2
        if no_link(n,q,mid,mark,leak)>=alpha:
            lo=mid
        else:
            hi=mid
    return lo


def sparse(n,q,repeats,mark,limit,one_end=False):
    """Probability of at most limit distinct pairs with any recognised trace."""
    k = np.arange(n+1)
    pairs = k*(k-1)//2
    if one_end:
        pairs += k*(n-k)
    return binom.pmf(k,n,q) @ binom.cdf(limit,pairs,1-(1-mark)**repeats)


def max_sites(q, limit, one_end):
    lo, hi = 1, 2
    while sparse(hi,q,100,.01,limit,one_end) >= .05:
        lo, hi = hi, hi*2
    while hi-lo>1:
        mid=(lo+hi)//2
        if sparse(mid,q,100,.01,limit,one_end)>=.05:
            lo=mid
        else:
            hi=mid
    return lo


def main(root, chart):
    shares = exposure(root)
    print('20 sites, mark .01. Level, area, dry-site recognition, q, floor, P0 at 100 per pair, independent, max repeats at leak 0/1e-5/1e-4')
    fig, (ax,bx) = plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
    xs = np.logspace(0,4,110).astype(int)
    for h in [-31,-65,-85]:
        for name in ['Gulf','outer']:
            f = shares[h,10,0,name]
            for recognition in [1,.25]:
                q = f*recognition
                print(h,name,recognition,*np.round([q,binom.cdf(1,20,q),no_link(20,q,100,.01),
                      (1-.01*q*q)**19000],6),*[ceiling(20,q,.01,s) for s in [0,1e-5,1e-4]])
    print('level -65. Width, rise, q, max fixed sites for 0/2 pairs both ends then one end, P0 and P<=2 at n=20')
    for width,rise in [(2,0),(10,0),(10,10),(25,0)]:
        q = shares[-65,width,rise,'Gulf']
        print(width,rise,round(q,6),*[max_sites(q,k,mode) for mode in [False, True] for k in [0,2]],
              *np.round([sparse(20,q,100,.01,k,mode) for mode in [False, True] for k in [0,2]],6))
    for n in [10,20,50,100]:
        f=shares[-65,10,0,'Gulf']
        print('size sensitivity', n, 'q', round(f,4), 'no linked pair ceiling', ceiling(n,f,.01,0))
    for width,rise in [(2,0),(10,0),(10,10),(25,0)]:
        ax.plot([19,31,45,65,75,83,85],[100*shares[-h,width,rise,'Gulf'] for h in [19,31,45,65,75,83,85]],
                'o-',label=f'{width} km strip, >{rise} m above sea')
    ax.set(xlabel='Sea level below present (m)',ylabel='Area still dry today (%)',title='Gulf landing environments')
    ax.legend(fontsize=8,frameon=False)
    q=shares[-65,10,0,'Gulf']
    for leak, label in [(0,'Shared locations'),(1e-5,'Also 1 inland trace per 100,000'),(1e-4,'Also 1 per 10,000')]:
        bx.semilogx(xs,[no_link(20,q,int(r),.01,leak) for r in xs],label=label)
    bx.semilogx(xs,(1-.01*q*q)**(190*xs),'--',label='New locations each time')
    bx.axhline(.05,color='#888888',ls=':')
    bx.set(title='20 sites at −65 m, all dry sites recognised', xlabel='Exchanges per pair',ylabel='Probability of zero identified links',ylim=(-.02,1.02))
    bx.legend(fontsize=8, frameon=False)
    fig.savefig(chart,dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]),sys.argv[2])
