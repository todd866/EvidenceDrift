"""Where do peak strains change? All group assignments use undeformed coordinates."""
from pathlib import Path
import sys
import numpy as np


def zones(cells):
    x,y,z = cells.T
    valid = y<56
    patch = valid&(abs(x+.5-72)<=4)&(abs(z+.5-34)<=2)
    lo = np.full((144,88),213)
    hi = np.full((144,88),-1)
    np.minimum.at(lo,(x[patch],z[patch]),y[patch])
    np.maximum.at(hi,(x[patch],z[patch]),y[patch])
    front = patch&(lo[x,z]==y)
    rear = patch&(hi[x,z]==y)
    around = valid&(abs(x+.5-72)<=24)&(abs(z+.5-34)<=16)
    parts = dict(front=front,inside=patch&~front&~rear,rear=rear,
                 above=around&(z<32),below=around&(z>=36),
                 sides=around&~patch&(z>=32)&(z<36),outside=~around)
    assert (sum(parts.values())==1).all()
    return dict(**parts,all=np.ones(len(x),bool))


def data(root,h,taper):
    return [np.load(root/f'{a}_{w}_{h}.npy') for a,w in [(0,8),(3,taper)]]


def paired(a,b):
    qa,qb = [np.quantile(v,[.95,1],axis=0) for v in (a,b)]
    return [*qa[0,:2],*qa[1,:2],*(100*(qb[:,:2]/qa[:,:2]-1)).ravel(),
            100*(b[:,2].sum()/a[:,2].sum()-1)]


def crossing(a,b,x):
    return ((a>x)&(b<=x)).sum(), ((a<=x)&(b>x)).sum(), ((a>x)&(b>x)).sum()


def report(root):
    parts = zones(np.load(root/'cells.npy'))
    for h,taper in [(.1,8),(.2,8),(.1,4),(.1,12)]:
        a,b = data(root,h,taper)
        print('step',h,'taper',taper)
        print('region n original_p95T p95C maxT maxC changes_pct_p95T p95C maxT maxC integral')
        for region,mask in parts.items():
            values = paired(a[mask],b[mask])
            print(region,mask.sum(),*(f'{v:.8f}' for v in values[:4]),*(f'{v:.3f}' for v in values[4:]))
        for i in [0,1]:
            print('TC'[i], 'cutoff fell rose stayed')
            for cut in [.001,.002,.003,.004,.005,.006,.008,.010,.012,.015,.020,.025,.030,.04,.05]:
                print(cut,*crossing(a[:,i],b[:,i],cut))


if __name__ == '__main__':
    report(Path(sys.argv[1]))
