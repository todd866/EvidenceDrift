"""One or two meeting locations with optional direct exchange."""
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.distance import cdist
from gulfmarket import grid, river_mask, extend, travel_costs, distances

INLAND = [(26, 32), (33, 44), (28, 69)]


def optimum(value, blocks):
    # Rows are locations, columns are independent benefits by pair of partners.
    solo = value.sum(axis=1)
    first = solo.argmax()
    second = np.maximum(value, value[first]).sum(axis=1).argmax()
    score = np.maximum(value[first], value[second]).sum()
    pair = first, second
    order = np.argsort(blocks, kind='stable')
    starts = np.r_[0, 1+np.flatnonzero(np.diff(blocks[order]))]
    upper = np.maximum.reduceat(value[order], starts, axis=0)
    groups = np.split(order, starts[1:])
    # max(x,y) = (x+y+|x-y|)/2. Bound all site pairs by block envelopes.
    totals = upper.sum(axis=1)
    bound = (cdist(upper, upper, 'cityblock')+totals[:, None]+totals[None, :])/2
    ii, jj = np.where(np.triu(bound >= score-1e-10))
    for k in np.argsort(-bound[ii, jj]):
        i, j = ii[k], jj[k]
        if bound[i, j] < score-1e-10:
            break
        a, b = groups[i], groups[j]
        actual = (cdist(value[a], value[b], 'cityblock')+solo[a,None]+solo[None,b])/2
        p, q = np.unravel_index(actual.argmax(), actual.shape)
        if actual[p,q] > score+1e-12:
            pair = a[p], b[q]
            score = actual[p,q]
    return first, pair


def journeys(z, h, river, exclusion=150):
    cost, lat, lon, _, ids = travel_costs(z,h,.5,30,3,rivers=river,inland=INLAND)
    i,j = np.triu_indices(9,1)
    take = (i//2 != j//2) | (i>=6)
    i,j = i[take],j[take]
    assert len(i) == 33 and len(set(ids)) == 9
    base = cost[i, ids[j]]
    assert np.isfinite(base).all()
    away = np.minimum.reduce([distances(lat.flat[k],lon.flat[k],lat,lon) for k in ids])
    keep = (z > h) & (away >= exclusion)
    loc = np.flatnonzero(keep)
    coords = np.c_[lat[keep],lon[keep]]
    extra = ((cost[i][:,loc]+cost[j][:,loc])/base[:,None]-1).T
    assert extra.min() >= -1e-8
    block = np.floor(coords[:,0])*100+np.floor(coords[:,1])
    return coords, extra, block, i, j


def solve(data, bonus, inland, focus=None):
    coords, extra, block, i, j = data
    weights = np.where(j<6, 1., inland)
    if focus is not None:
        weights[(i==focus)|(j==focus)] *= 4
    weights /= weights.sum()
    vals = np.maximum(0, bonus-extra)*weights
    first, pair = optimum(vals, block)
    one = vals[first].sum()
    a, b = vals[list(pair)]
    two = np.maximum(a,b).sum()
    served = np.sum(weights[np.maximum(a,b)>0])
    def pos(k):
        return tuple(float(round(c,2)) for c in coords[k])
    print('bonus/inland/focus',bonus,inland,focus,'solo',pos(first),'pair',*(pos(k) for k in pair),
          'one/two/gain/served %',*np.round(np.array([one,two,two-one,served])*100,3),flush=True)
    if focus is None and inland==1 and bonus==.10:
        for index in pair:
            keep = distances(*coords[index], *coords.T) > 300
            _, alternative = optimum(vals[keep], block[keep])
            other = vals[keep][list(alternative)].max(axis=0).sum()
            print('exclude 300 km around', pos(index), 'loss in points', round(float(100*(two-other)),3))
    return coords[list(pair)], np.array([one, two])*100


def main(root, chart):
    z = grid(root)
    river = river_mask(root,z)
    rows = []
    for h in [-31,-65,-85]:
        for label, mask in [('land',None),('rivers',river),('valley',extend(river))]:
            print('scenario',h,label)
            data = journeys(z,h,mask)
            for w in [0,1]:
                pair, scores = solve(data,.10,w)
                rows.append((h,label,w,pair,scores))
            if h == -65:
                for t in [.03,.25]:
                    solve(data,t,1)
                for k in [6,7,8]:
                    solve(data,.10,1,k)
    for exclusion in [0,300,500]:
        print('rivers -65 minimum distance',exclusion)
        solve(journeys(z,-65,river,exclusion),.10,1)
    fig, axes = plt.subplots(1,3,figsize=(11,4.7),layout='constrained')
    for ax, t in zip(axes, [.03,.10,.25]):
        data = journeys(z,-65,river)
        coords, extra, block, i,j = data
        val = np.maximum(0,t-extra)/len(i)
        solo, pair = optimum(val,block)
        ax.contourf(np.arange(420)/6+15+1/12, 45-(np.arange(300)+.5)/6, z,
                    levels=[-12000,-65,10000],colors=['#dbeaf2','#efe7ce'])
        ax.scatter(*np.array(INLAND).T[::-1],marker='^',s=30,c='#5d4739')
        from gulfmarket import PORTS
        ax.scatter(*np.array(list(PORTS.values())).T[::-1],marker='o',s=16,c='#5d4739')
        ax.scatter(*coords[list(pair)].T[::-1],s=185,c='none',edgecolors='#13776d',lw=2)
        ax.scatter(*coords[solo][::-1],s=85,c='#b42829',marker='*')
        ax.set(xlim=(18,80),ylim=(-2,41),title=f'Benefit {round(t*100)}%  •  {np.sum(val[list(pair)].max(axis=0)>0)}/33 use a site',
               xlabel='Longitude (°E)',aspect=1.05)
    axes[0].set_ylabel('Latitude (°N)')
    fig.suptitle('Where would households meet?   Star = best single site    Rings = best pair')
    fig.supxlabel('Triangles mark inland partners. Dots mark coastal search targets.   Sea level −65 m.',fontsize=10)
    fig.savefig(chart,dpi=145)
    return rows


if __name__ == '__main__':
    main(Path(sys.argv[1]),sys.argv[2])
