"""Possible shared work areas and chains of encounters near Temara."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from temarashore import SITES,grid,levels,paths,ocean

NAMES = ['Contrebandiers','El Mnasra','El Harhoura 2','Dar es-Soltan 2','Dar es-Soltan 1']
H = [33+57/60+8.9/3600,-6-55/60-32.5/3600]


def inventory(path):
    with open(path/'ages.csv',encoding='utf-8-sig') as f:
        rows = [r for r in csv.DictReader(f) if r['COUNTRY']=='Morocco']
    coords = []
    for name in NAMES:
        dates = [r for r in rows if r['SITE']==name and float(r['MIN_AGE'])<=105
                 and float(r['MAX_AGE'])>=95]
        coord, = set((float(r['LAT']),float(r['LON'])) for r in dates)
        coords.append(coord)
        print(name,len(dates),'possible dates and number of rows by date 95 to 105',
              *[sum(float(r['MIN_AGE'])<=t<=float(r['MAX_AGE']) for r in dates)
                for t in range(95,106)])
    np.testing.assert_array_equal(coords[3],coords[4])
    return np.array(coords[:4])


def chain(pair):
    # Prim's algorithm. A link costs the longer of two trips to a common cell.
    included = {0}
    remaining = set(range(len(pair)))-included
    worst = 0.
    while remaining:
        cost,j = min((pair[i,j],j) for i in included for j in remaining)
        worst = max(worst,cost)
        included.add(j)
        remaining.remove(j)
    return worst


def measure(d,mask):
    v = d[:,mask]
    pair = np.array([[np.maximum(a,b).min() for a in v] for b in v])
    single = v.max(0).min()
    short = v[:3].max(0).min()
    bypass = pair[np.ix_([0,1,3],[0,1,3])]
    return np.array([short,single,chain(pair),chain(bypass)])


def alternatives(dry,s,shore,d,budget=5):
    # A hypothetical base can send a party to meet each of C, E and D.
    feasible = dry.copy()
    for i in [0,1,3]:
        targets = np.argwhere(shore & (d[i]<=budget))
        if not len(targets):
            return np.zeros_like(dry)
        routes,offset = paths(dry,s,targets)
        assert offset==0
        feasible &= routes.min(0)<=budget
    return feasible


def report(path):
    archived = inventory(path)
    local = np.array([SITES[0],SITES[1],H,SITES[2]])
    for factor in [1,2]:
        z,s,_ = grid(path,factor)
        print("arcsec",15*factor,"location differences km",
              *np.round(np.linalg.norm((local-archived)*240/factor*s,axis=1),3))
        for name,loc in [('papers',local),('inventory',archived)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            out = []
            options = []
            for t in range(95,106):
                for i,h in enumerate(levels(path)[t]):
                    dry = z>h
                    shore = dry & (ndi.distance_transform_edt(~ocean(z,h),sampling=s)<=1)
                    d,offset = paths(dry,s,sites)
                    assert offset<1
                    if i==0:
                        options.append(alternatives(dry,s,shore,d))
                    out.append([t,i,*measure(d,shore),*measure(d,dry)])
            now = ocean(z,0)
            for tag,mask in zip(["95","100","105","always","ever"],
                                [options[0],options[5],options[10],
                                 np.all(options,axis=0),np.any(options,axis=0)]):
                print(name,tag,"candidate sq km total and underwater today",
                      round(float(mask.sum()*s.prod()),3),round(float((mask&now).sum()*s.prod()),3))
            r = np.array(out)
            main = r[r[:,1]==0]
            print(name,"age CEH all chain bypass on shore, then on any dry cell")
            for row in main:
                print(int(row[0]),*(f"{v:.3f}" for v in row[2:]))
            for label,table in [('central',main),('with_bounds',r)]:
                for budget in (4,5,6):
                    ok = table[:,2:]<=budget
                    relay = ok[:,2]&~ok[:,1]&~ok[:,3]
                    print(label,budget,'accessible counts then H essential with no common shore, '
                          'and of those with dry bypass',*ok.sum(0),relay.sum(),(relay&ok[:,7]).sum())


if __name__=="__main__":
    report(Path(sys.argv[1]))
