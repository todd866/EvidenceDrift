"""Resolution of a two-location gradient under specified noise models."""
import sys
from pathlib import Path
import numpy as np
from scipy.special import ndtr
from oahub import read, travel, arc

SITES = np.array([[28.75,52.75],[26.25,56.25],[33,36]])


def standard(x):
    return (x-x.mean(axis=-1,keepdims=True))/x.std(axis=-1,keepdims=True)


def accuracy(x, r, cov):
    # Positive difference selects location zero. Symmetric under label swap.
    u,v = standard(x)
    d = u-v
    if np.allclose(d,0):
        return .5
    return ndtr(r*(u@d)/np.sqrt((1-r*r)*(d@cov@d)))


def cv(x,y,blocks):
    loss = np.zeros((len(x),len(y)))
    for b in np.unique(blocks):
        test = blocks==b
        for row,t in zip(loss,x):
            slope,off = np.polyfit(t[~test],y[~test],1)
            row[test] = (y[test]-off-slope*t[test])**2
    return np.sqrt(loss.mean(axis=1))/y.std()


def report(x,y,geo,age):
    n = len(y)
    u,v = standard(x)
    d = u-v
    obs = standard(y)
    gap = d@obs/n
    print('r1 r2 distance_r tie_shift',*(f'{a:.6f}' for a in
          (u@obs/n,v@obs/n,u@v/n,abs(gap)/np.sqrt(d@d/n))))
    blocks = np.floor(geo/10)@np.array([100,1])
    kernel = .5*np.eye(n)+.5*(blocks[:,None]==blocks)
    print('accuracy independent, block correlated at r=.34 then .8',
          *(f'{accuracy(x,r,c):.4f}' for r in (.34,.8) for c in (np.eye(n),kernel)))
    print('blocked RMSE in outcome SDs',*(f'{a:.5f}' for a in cv(x,y,blocks)))
    rng = np.random.default_rng(413)
    for r in (.34,.8):
        noise = rng.normal(size=(20000,n))
        print('simulated independent correct',r,
              *(round(float(((r*t+np.sqrt(1-r*r)*noise)@delta>0).mean()),4)
                for t,delta in [(u,d),(v,-d)]))
    print('geographic blocks with largest shares of squared contrast, SW corner, n, share, youngest and oldest group means')
    for b in sorted(np.unique(blocks),key=lambda b:-np.sum(d[blocks==b]**2))[:3]:
        j = blocks==b
        print(int(b//100)*10,int(b%100)*10,j.sum(),round(float(d[j]@d[j]/(d@d)),4),
              round(age[j].min()),round(age[j].max()))


def main(root):
    data,_,grid = read(root)
    age,lat,lon,k,w = data[data[:,4]>.75].T
    geo = np.column_stack((lat,lon))
    print('separation km',round(arc(SITES[:1],SITES[1:2])[0,0]))
    for sea,cost in [(-80,5),(-50,5),(-100,5),(-80,1)]:
        c,x,_ = travel(geo,grid,sea,cost)
        idx = arc(SITES,c).argmin(axis=1)
        print('sea cost',sea,cost,'cells',c[idx].tolist())
        east = (lat>=30)&(lat<40)&(lon>=60)&(lon<70)
        other = (lat>=40)&(lat<50)&(lon>=70)&(lon<80)
        for label,j,target in [('Hormuz',age>=0,1),('dated',age>0,1),
                               ('drop5',~east,1),('drop6',~(east|other),1),
                               ('over5k',age>5000,1),('Levant',age>=0,2)]:
            print(label,j.sum())
            report(x[idx[[0,target]]][:,j],k[j],geo[j],age[j])


if __name__=='__main__':
    main(Path(sys.argv[1]))
