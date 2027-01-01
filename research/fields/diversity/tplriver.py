"""Conditional access via drainage paths on modern relief near Tam Pà Ling."""
from pathlib import Path
import hashlib
import sys
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree
import shapefile
from affine import Affine
import pyflwdir
from tplshore import LAT, LON, HASH, relief, distances


def model(root, bounds):
    for k, digest in HASH.items():
        if k.endswith('.tif'):
            assert hashlib.sha256((root/k).read_bytes()).hexdigest() == digest
    z, d, x, y = relief(root)
    w, s, e, n = bounds
    rows, cols = (y >= s) & (y < n), (x >= w) & (x < e)
    z, d = [v[np.ix_(rows, cols)] for v in (z, d)]
    t = Affine(1/240, 0, w, 0, -1/240, n)
    f = pyflwdir.from_dem(z, transform=t, latlon=True)
    return z, d, x[cols], y[rows], f, f.upstream_area(unit='km2')


def planar(lon, lat):
    return np.column_stack(((lon-LON)*104.4, (lat-LAT)*111.2))


def compare(root, model):
    z, d, x, y, f, area = model
    assert hashlib.sha256((root/'ne92.zip').read_bytes()).hexdigest() == 'ded71b01870855ccfe19b51f2ec14c9bb48fae23c0e9f3c11974d426433b5c38'
    with shapefile.Reader(str(root/'ne92.zip')) as shp:
        line, = [np.array(r.shape.points) for r in shp.iterShapeRecords() if r.record.name == 'Cả']
    line = line[::-1]
    lon, lat = line.T
    km = np.r_[0, np.cumsum(distances(lat[1:], lon[1:], lat[:-1], lon[:-1]))]
    tail = distances(LAT, LON, lat, lon)
    print('Ca vertices, length, closest gap, river to closest', len(line), round(km[-1], 2),
          round(tail.min(), 2), round(km[tail.argmin()], 2))
    pts = np.column_stack([np.interp(np.arange(0, km[-1], 1), km, c) for c in (lon, lat)])
    for cutoff in (100, 1000, 10000):
        i, j = np.where((area >= cutoff) & (z > 0))
        delta = cKDTree(planar(x[j], y[i])).query(planar(*pts.T))[0]
        print('Ca to any drainage', cutoff, 'median/p90 km', np.round(np.percentile(delta, [50, 90]), 2))
    return line


def profiles(model, cutoff):
    z, d, x, y, f, area = model
    # Screen every eligible exit within 120 km, then trace each to sea or grid edge.
    ids = np.flatnonzero((area >= cutoff) & (d <= 120) & (z > 0))
    return ids


def routes(model, level, ids):
    z, d, x, y, f, area = model
    lab, _ = ndimage.label(z <= level)
    assert lab[-1, -1] > 0
    sea = lab == lab[-1, -1]
    direct = d[sea].min()
    current = ids.copy()
    length = np.zeros(len(ids))
    while True:
        target = f.idxs_ds[current]
        take = (~sea.ravel()[current]) & (target != current)
        if not take.any():
            break
        r, c = np.unravel_index(current[take], z.shape)
        i, j = np.unravel_index(target[take], z.shape)
        length[take] += distances(y[r], x[c], y[i], x[j])
        current[take] = target[take]
    # Exclude drainage that ends at a land boundary before reaching connected ocean.
    keep = sea.ravel()[current]
    return direct, sea, length, keep


def path(model, start, sea):
    z, d, x, y, f, area = model
    seq = [start]
    while not sea.flat[seq[-1]]:
        target = f.idxs_ds[seq[-1]]
        assert target != seq[-1]
        seq.append(target)
    i, j = np.unravel_index(seq, z.shape)
    return x[j], y[i], z[i, j]


def evaluate(model, level, detail):
    z, d, x, y, f, area = model
    ids = profiles(model, 100)
    direct, sea, length, keep = routes(model, level, ids)
    print('level', level, 'direct km', round(direct, 2), 'eligible/connected', len(ids), keep.sum())
    selected = []
    for cutoff in (100, 1000, 10000):
        ok = keep & (area.ravel()[ids] >= cutoff)
        if not ok.any():
            print(cutoff, 'no path')
            continue
        a, b = d.ravel()[ids[ok]], length[ok]
        k = np.argmax((direct-a)/b)
        line = path(model, ids[ok][k], sea)
        lon, lat, h = line
        check = distances(lat[:-1], lon[:-1], lat[1:], lon[1:]).sum()
        assert abs(check/b[k]-1) < .01
        print(cutoff, 'exit lon/lat altitude, last km, river km, ratio',
              *np.round([lon[0], lat[0], h[0], a[k], b[k], (direct-a[k])/b[k]], 3))
        if detail:
            for price in (.25, .5, .75, 1):
                cost = a + price*b
                j = cost.argmin()
                print('  price', price, 'foot/river/cost km', *np.round([a[j], b[j], cost[j]], 2))
        selected.append(line)
    return selected


def shelters(km, daily):
    return max(0, int(np.ceil(km/daily))-1)


def plot(model, paths, line, chart):
    z, d, x, y, f, area = model
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.7), layout='constrained')
    ax.imshow(z, extent=(99, 113, 15, 25), cmap='terrain', vmin=-600, vmax=1800, aspect=1.06)
    ax.contour(x, y, z, levels=[-65], colors='#263449', linewidths=.9)
    ax.plot(*line.T, color='#8c1150', lw=1.5, label='Mapped Cả today')
    ax.scatter(LON, LAT, marker='*', color='black', s=100, zorder=5, label='Tam Pà Ling')
    for (lon, lat, _), color, label in zip(paths[1:], ['#1626ac', '#8d3e01'], ['1,000 km²', '10,000 km²']):
        ax.plot(lon, lat, color=color, lw=1.5, label=label)
        ax.plot([lon[0], LON], [lat[0], LAT], color=color, ls='--')
    ax.set(xlim=(103, 108.5), ylim=(17.5, 21.3), title='Drainage paths at −65 m', xlabel='Longitude (°E)', ylabel='Latitude (°N)')
    ax.legend(fontsize=8, loc='lower left')
    bx.axhline(0, color='#333333', lw=1)
    trips = np.arange(1, 51)
    for spacing in (15, 30, 60):
        charge = 10
        a, b = 109.696, 538.223
        margin = 407.23-a-.5*b
        count = shelters(b, spacing)
        print('spacing, stops, first profitable crossing count', spacing, count,
              int(np.floor(count*charge/margin))+1)
        bx.plot(trips, margin*trips-count*charge, label=f'{spacing} km between stops (max)')
    bx.set(title='If a maintained route halves cost per km', xlabel='One-way journeys sharing the investment',
           ylabel='Cumulative saving (land km equivalent)')
    bx.legend(fontsize=8)
    fig.savefig(chart, dpi=145)


def main(root, chart):
    data = model(root, (99, 15, 113, 25))
    line = compare(root, data)
    for level in [0, -28, -65, -80]:
        paths = evaluate(data, level, level == -65)
        if level == -65:
            # Plot constants below are rounded values of the middle route.
            lon, lat, _ = paths[1]
            assert round(float(distances(LAT, LON, lat[0], lon[0])), 3) == 109.696
            assert round(float(distances(lat[:-1], lon[:-1], lat[1:], lon[1:]).sum()), 3) == 538.223
            plot(data, paths, line, chart)
    cropped = model(root, (101, 16, 112, 23))
    print('smaller window')
    evaluate(cropped, -65, False)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
