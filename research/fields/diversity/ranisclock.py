"""Combine published migration-time fits with conditional displacement scenarios."""
from hashlib import sha256
from pathlib import Path
import re
import sys
import numpy as np
import pymupdf
from scipy.stats import gamma
from oahub import ANCHORS, arc, read, travel

END = np.array([[50.75, 11.75]])  # approximate Ranis region on existing grid
POINTS = {k: ANCHORS[k] for k in ('Anatolia','Levant','Zagros','Gulf')}
POINTS['Hormuz'] = (26.25,56.25)


def fits(path):
    if sha256(path.read_bytes()).hexdigest() != '613e6e466fd12bb215b51a431697e7d063d3ae1b0e4676902bd57023432a83c7':
        raise ValueError('supplement')
    with pymupdf.open(path) as doc:
        table = ' '.join(doc[114].get_text().split())
    rows = re.findall(r'(Ranis13 & Zlatý kůň|Ranis13|Zlatý kůň) (AA Map|deCODE) '
                      r'(\d+) \((\d+) - (\d+)\) ([\d.]+) (\d+) - (\d+) ([\d.]+)', table)
    if len(rows) != 6:
        raise ValueError('Table 13.4')
    return [(name, label, *map(float, values)) for name,label,*values in rows]


def model(mean, k):
    return gamma(k, scale=mean/k)


def required(distance, dist, late=.1, residence=0):
    # Late = share of fitted migration occurring after departure.
    budget = dist.ppf(late) - residence
    return distance/budget if budget > 0 else np.inf


def routes(grid, sea):
    cells, paths, direct = travel(END,grid,sea,0)
    for name, anchor in POINTS.items():
        delta = arc(cells,np.array([anchor]))[:,0]
        j = delta.argmin()
        yield name, cells[j], delta[j], direct[j,0], paths[j,0]


def main(root):
    rows = fits(root/'rs1.pdf')
    print('pulse corners',43400+56*29,46580+98*29)
    print('map, mean, k, reported span in years, fitted mass in span, 10th percentile, LRT')
    for name,label,t,lo,hi,k,a,b,lrt in rows:
        d = model(t,k)
        print(f'{name} {label} {t:g} {k:g} {(b-a)*29:.0f} {d.cdf(b)-d.cdf(a):.4f} {d.ppf(.1):.2f} {lrt:g}')
    joint = [model(t,k) for name,_,t,_,_,k,*_ in rows if '&' in name]
    print('after departure mass by generations before sample')
    for g in (10,20,40,60,80,100):
        print(g, *(f'{d.cdf(g):.4f}' for d in joint))
    grid = read(root)[2]
    print('sea anchor lat lon snap_km arc_km grid_km | AA then deCODE km/gen for mean, 90%, 95%, 90% + 10 gen residence, late share at 100 km/gen')
    for sea in (-40,-70,-100):
        for name,(lat,lon),snap,air,km in routes(grid,sea):
            print(sea,name,lat,lon,f'{snap:.1f} {air:.1f} {km:.1f}',end='')
            for d in joint:
                print(f' | {km/d.mean():.1f} {required(km,d):.1f} {required(km,d,.05):.1f} {required(km,d,.1,10):.1f} {d.cdf(km/100):.4f}',end='')
            print()


if __name__ == '__main__':
    main(Path(sys.argv[1]))
