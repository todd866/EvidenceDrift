"""Time stratification and later geographical gradients in the published design."""
from pathlib import Path
import sys
import numpy as np
from oahub import read, travel, arc, corr
from hubpower import SITES, standard


def partition(age):
    return np.digitize(age,[1,5001,10001,20001])


def within(x,bins):
    y = x.astype(float).copy()
    for b in np.unique(bins):
        j = bins==b
        y[...,j] -= y[...,j].mean(axis=-1,keepdims=True)
    return y


def top(c,x,k):
    r = corr(x,k)
    i = r.argmax()
    return '%.2f %.2f %.4f'%(*c[i],r[i])


def main(root):
    data,_,grid = read(root)
    age,lat,lon,k,w = data[data[:,4]>.75].T
    geo = np.column_stack((lat,lon))
    c,x,raw = travel(geo,grid,-80,5)
    valid = raw.min(1)<=2000
    c,x,raw = c[valid],x[valid],raw[valid]
    sites = np.vstack([SITES,[34.5,48.1],[39,34],[28,69]])
    idx = arc(sites,c).argmin(1)
    print('upland Hormuz Levant Ganj vicinity Anatolia Indus',c[idx].tolist())
    bins = partition(age)
    print('sample n mean KB | reference r | peak lat lon r')
    for label,j in [('all',age>=0),('dated',age>0),('over5',age>5000),('over8',age>8000),
                    ('over10',age>10000),('over12',age>12000),
                    *((str(b),bins==b) for b in range(5))]:
        near = raw[:,j].min(1)<=2000
        print(label,j.sum(),f'{k[j].mean():.6f}',*('%.4f'%v for v in corr(x[idx][:,j],k[j])),
              top(c[near],x[near][:,j],k[j]))
    print('covariance decomposition: n, raw, within, between, within correlation, between-only peak')
    for j in [age>=0,age>0,age>5000,age>10000]:
        v = standard(x[idx][:,j])
        y = standard(k[j])
        b = bins[j]
        inside = within(y,b)
        for t in (v[1],v[2],v[1]-v[2]):
            print(j.sum(),*(f'{a:.5f}' for a in [t@y/len(y),t@inside/len(y),t@(y-inside)/len(y)]))
        print('within correlations',*('%.4f'%v for v in corr(within(x[idx][:,j],b),inside)))
        near = raw[:,j].min(1)<=2000
        print('age only',top(c[near],x[near][:,j],y-inside))
    print('band n contribution to overall Hormuz minus Levant, within, between')
    for mask in [age>=0,age>0]:
        v = standard(x[idx][:,mask])
        y = standard(k[mask])
        b = bins[mask]
        t = v[1]-v[2]
        inside = within(y,b)
        for group in np.unique(b):
            j = b==group
            print(group,j.sum(),*(f'{t[j]@a[j]/len(y):.5f}' for a in [y,inside,y-inside]))
    print('over 10 ka, leave-one-out range in Hormuz minus Levant')
    for b in [age>10000,bins==2]:
        gaps = []
        for i in np.flatnonzero(b):
            j = b&(np.arange(len(age))!=i)
            a,h,l = corr(x[idx][:,j],k[j])[:3]
            gaps.append(h-l)
        print(b.sum(),round(min(gaps),4),round(max(gaps),4))
    print('alternative boundaries | sample | between contribution | within contribution')
    for cuts in [[1,4001,8001,18001],[1,6001,12001,22001],[1,8001],[1,10001],[1,20001]]:
        for j in [age>=0,age>0]:
            v = standard(x[idx][:,j])
            y = standard(k[j])
            t = v[1]-v[2]
            ins = within(y,np.digitize(age[j],cuts))
            print(cuts,j.sum(),f'{t@(y-ins)/len(y):.5f}',f'{t@ins/len(y):.5f}')
    print('simulation: all dated groups, earlier target, later target, boundary, means, gap median, Hormuz wins, gap >= observed')
    j = age>0
    v = x[idx][:,j]
    y = k[j]
    b = bins[j]
    rng = np.random.default_rng(2160)
    noise = rng.normal(size=(20000,j.sum()))
    for early,late in [(2,2),(2,3),(2,1),(1,2),(1,1)]:
        for split in [5000,8000,10000]:
            for means in [False,True]:
                # The late source takes effect only in younger rows.
                signal = np.where(age[j]>split,v[early],v[late])
                draws = generate(signal,y,b,noise,means)
                d = standard(v)[1]-standard(v)[2]
                gap = standard(draws)@d/j.sum()
                print(early,late,split,int(means),*(f'{a:.4f}' for a in
                      [np.median(gap),np.mean(gap>0),np.mean(gap>=standard(y)@d/j.sum())]))


    print('age restricted shuffles: cuts, median, 2.5%, 97.5%, Hormuz wins, gap >= observed')
    d = standard(v)[1]-standard(v)[2]
    for cuts in [[],[5001,10001,20001],[4001,8001,18001],[6001,12001,22001],[10001]]:
        draws = shuffle(y,np.digitize(age[j],cuts),rng,20000)
        gap = standard(draws)@d/j.sum()
        print(cuts,*(f'{a:.5f}' for a in [np.median(gap),*np.quantile(gap,[.025,.975]),
                                      np.mean(gap>0),np.mean(gap>=standard(y)@d/j.sum())]))
    print('common distance slopes with no age offsets, early, late, median, Hormuz wins, gap >= observed')
    for early,late in [(2,2),(2,3),(2,1),(1,2),(1,1)]:
        signal = np.where(age[j]>10000,v[early],v[late])
        draws = .6*standard(signal)+.8*noise
        gap = standard(draws)@d/j.sum()
        print(early,late,*(f'{a:.5f}' for a in
                      [np.median(gap),np.mean(gap>0),np.mean(gap>=standard(y)@d/j.sum())]))


    print('within age shuffles: n, observed gap, median gap, gap >= observed, Hormuz r >= observed, both')
    for mask in [age>=0,age>0,bins==2,age>10000]:
        t = standard(x[idx][:,mask])
        y0 = k[mask]
        sims = standard(shuffle(y0,bins[mask],rng,20000))
        actual = standard(y0)
        diff = t[1]-t[2]
        gap = sims@diff/len(y0)
        large = gap>=actual@diff/len(y0)
        high = sims@t[1]>=actual@t[1]
        print(len(y0),*(f'{a:.6f}' for a in [actual@diff/len(y0),np.median(gap),
                                              large.mean(),high.mean(),(high&large).mean()]))
    print('sample, r westward northward, blocked RMSE in SD: training mean, west, plane, upland, Hormuz, Levant, Ganj')
    for mask in [age>=0,age>0,bins==2,age>10000,(bins==2)&(lon>25)]:
        coords = geo[mask]
        targets = k[mask]
        cols = [np.zeros((len(coords),0)),coords[:,1:],coords,*[t[:,None] for t in x[idx[:4]][:,mask]]]
        blocks = np.floor(coords/10)@np.array([100,1])
        print(len(coords),*(f'{a:.4f}' for a in corr(np.array([-lon[mask],lat[mask]]),targets)),
              *(f'{heldout(t,targets,blocks):.4f}' for t in cols))


    g = bins==2
    print('5-10 ka groups, degrees E, degrees N, Hormuz distance, Levant distance, KB')
    for i in np.flatnonzero(g):
        print(f'{lon[i]:.2f} {lat[i]:.2f} {x[idx[1],i]:.0f} {x[idx[2],i]:.0f} {k[i]:.6f}')
    print('without west pair',corr(x[idx][:,g&(lon>25)],k[g&(lon>25)]).round(5).tolist())
    if len(sys.argv)>2:
        plot(x[idx],k,age,lon,sys.argv[2])


def plot(v,k,age,lon,out):
    import matplotlib.pyplot as plt
    fig,axes = plt.subplots(2,2,figsize=(9,6),sharey='row',sharex=True)
    for row,(mask,text) in enumerate([((age>5000)&(age<=10000),'5–10 ka'),(age>10000,'Older than 10 ka')]):
        for col,site in enumerate(['Hormuz','Levant']):
            a = axes[row,col]
            t = v[col+1,mask]/1000
            y = k[mask]
            a.scatter(t,y,c=np.where((lon[mask]<25)&(row==0),'#bd5124','#147673'),s=38)
            a.set_title(f'{site}   ·   {text}   ·   r = {np.corrcoef(t,y)[0,1]:.2f}',loc='left',size=11)
            a.spines[['top','right']].set_visible(False)
            if col==0:
                a.set_ylabel('Corrected allele sharing')
            if row:
                a.set_xlabel('Route cost (1,000 land km equivalents)')
            else:
                a.text(.04,.87,'Iron Gates in orange',transform=a.transAxes,color='#9a3c18',fontsize=9)
    fig.tight_layout()
    fig.savefig(out,dpi=130)
def heldout(x,y,blocks):
    x = np.column_stack((np.ones(len(y)),x))
    pred = np.zeros_like(y,dtype=float)
    for b in np.unique(blocks):
        test = blocks==b
        fit,_,rank,_ = np.linalg.lstsq(x[~test],y[~test],rcond=None)
        assert rank==x.shape[1]
        pred[test] = x[test]@fit
    return np.sqrt(np.mean((pred-y)**2))/y.std()
def shuffle(y,bins,rng,n):
    out = np.empty((n,len(y)))
    for group in np.unique(bins):
        ix = bins==group
        out[:,ix] = rng.permuted(np.broadcast_to(y[ix],(n,ix.sum())),axis=1)
    return out
def generate(signal,y,b,noise,means,r=.6):
    out = np.empty_like(noise)
    for group in np.unique(b):
        ix = b==group
        out[:,ix] = r*standard(signal[ix])+np.sqrt(1-r*r)*noise[:,ix]
        if means:
            out[:,ix] = y[ix].mean()+y[ix].std()*out[:,ix]
    return out


if __name__=='__main__':
    main(Path(sys.argv[1]))
