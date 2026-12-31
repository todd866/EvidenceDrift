"""Moroccan occupation ranges intersecting 95–105 ka. No site coordinates emitted."""
import csv
from collections import Counter
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import numpy as np
from scipy import ndimage as ndi
import rasterio
from shelfarea import levels, R


def overlaps(row):
    return float(row['MIN_AGE']) <= 105 and float(row['MAX_AGE']) >= 95


def read(path):
    with open(path/'ages.csv',encoding='utf-8-sig') as f:
        rows = [r for r in csv.DictReader(f) if r['COUNTRY']=='Morocco' and overlaps(r)]
    sites = {}
    for r in rows:
        loc = float(r['LAT']),float(r['LON'])
        assert sites.setdefault(r['SITE'],loc)==loc
    report = ''.join(ET.parse(path/'biz.xml').getroot().itertext())
    import re
    deg,minute,second = map(int,re.search(r'Bizmoune Cave \([^)]*?N, (\d+)°(\d+)′(\d+)″ W',report).groups())
    sites['Alternative'] = sites['Bizmoune'][0],-(deg+minute/60+second/3600)
    return rows,sites


def edge(z,h):
    wet = z<=h
    seed = np.zeros_like(wet)
    seed[:,0] = wet[:,0]  # Atlantic
    connected = ndi.binary_propagation(seed,mask=wet)
    return connected & ~ndi.binary_erosion(connected,border_value=1)


def km(lat,lon,y,x):
    a,b,u,v = [np.deg2rad(t) for t in (lat,lon,y,x)]
    return 2*R*np.arcsin(np.sqrt(np.sin((a-u)/2)**2 + np.cos(a)*np.cos(u)*np.sin((b-v)/2)**2))


def measure(path,sites,heights):
    with rasterio.open(path/'ETOPO_2022_v1_15s_N45W015_surface.tif') as ds:
        assert ds.shape==(3600,3600) and ds.bounds==(-15,30,0,45)
        z = ds.read(1,window=((1920,3600),(0,3600))) # 37 N to 30 N
        assert np.all(z>ds.nodata)
        land = {k:z[ds.index(x,y)[0]-1920,ds.index(x,y)[1]] for k,(y,x) in sites.items()}
    distances = {}
    for h in sorted(set(heights)):
        i,j = np.where(edge(z,h))
        y,x = 37-(i+.5)/240,-15+(j+.5)/240
        distances[h] = {k:float(km(a,b,y,x).min()) if land[k]>h else 0.
                        for k,(a,b) in sites.items()}
    return distances


def groups(sites,radius):
    from itertools import combinations
    parts = [{k} for k in sites]
    for a,b in combinations(sites,2):
        if km(*sites[a],*sites[b])<=radius:
            u,v = [next(g for g in parts if k in g) for k in (a,b)]
            if u!=v:
                u.update(v)
                parts.remove(v)
    return parts


def main(path):
    rows,sites = read(path)
    sea = levels(path)
    wave = [sea[t] for t in range(95,106)]
    heights = [0]+[v for triple in wave for v in triple]
    d = measure(path,sites,heights)
    counts = Counter(r['SITE'] for r in rows)
    print('Location change km',round(float(km(*sites['Bizmoune'],*sites['Alternative'])),1))
    print('Rows, present, 100 ka, central min/max, all scenarios min/max km')
    for k in sites:
        central = [d[v[0]][k] for v in wave]
        all_d = [d[h][k] for h in heights[1:]]
        print(k,counts[k],*(round(v,1) for v in [d[0][k],d[sea[100][0]][k],
                min(central),max(central),min(all_d),max(all_d)]))
    near = [k for k in counts if d[sea[100][0]][k]<=10]
    print('Maximum separation of near sites km', round(float(max(
        km(*sites[a],*sites[b]) for a in near for b in near)),2))
    print('Rows left after removing near sites',sum(counts[k] for k in counts if k not in near))
    for alternative in (False,True):
        loc = {k:sites[k] for k in counts}
        if alternative:
            del loc['Bizmoune']
            loc['Alternative'] = sites['Alternative']
        for radius in (5,10,15,20,25):
            parts = groups(loc,radius)
            print('Alternative' if alternative else 'Archive','link km',radius,'groups',len(parts),
                  'with a site within 10/20 km',*[sum(any(d[sea[100][0]][k]<=cut for k in g)
                                                    for g in parts) for cut in (10,20)])
    mid = [a for a in rows if 95<=float(a['MID_AGE'])<=105]
    for v in [rows,mid]:
        print('Rows, sites',len(v),len(set(a['SITE'] for a in v)))
        for alt in (False,True):
            names = ['Alternative' if alt and r['SITE']=='Bizmoune' else r['SITE'] for r in v]
            print('Alternative' if alt else 'Archive','within 10/20/30 km at 100 ka (rows,sites)',
                  [(len(g),len(set(g))) for radius in (10,20,30)
                   for g in [[k for k in names if d[sea[100][0]][k]<=radius]]])


if __name__=='__main__':
    main(Path(sys.argv[1]))
