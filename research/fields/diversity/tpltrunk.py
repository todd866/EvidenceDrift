"""Price upstream travel separately on main channels and tributaries."""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage
import matplotlib.pyplot as plt
from tplriver import model, profiles, distances


def lengths(data, level, limits):
    z, d, x, y, f, area = data
    lab, _ = ndimage.label(z <= level)
    assert lab[-1, -1]
    sea = lab == lab[-1, -1]
    ids = profiles(data, 100)
    cur = ids.copy()
    total = np.zeros(len(ids))
    major = np.zeros((len(ids), len(limits)))
    while True:
        target = f.idxs_ds[cur]
        pick = (~sea.ravel()[cur]) & (target != cur)
        if not pick.any():
            break
        r, c = np.unravel_index(cur[pick], z.shape)
        i, j = np.unravel_index(target[pick], z.shape)
        step = distances(y[r], x[c], y[i], x[j])
        total[pick] += step
        major[pick] += step[:, None]*(area[r,c,None] >= limits)
        cur[pick] = target[pick]
    ok = sea.ravel()[cur]
    return d[sea].min(), d.ravel()[ids[ok]], total[ok], major[ok], area.ravel()[ids[ok]]


def frontier(direct, land, total, trunk, price):
    other = land + price*(total-trunk)
    elig = trunk > 0
    base = min(direct, other[~elig].min(initial=np.inf))
    cut = (base-other[elig])/trunk[elig]
    idx = np.where(elig)[0][cut.argmax()]
    return idx, cut.max()


def screen(data):
    limits = np.array([5000, 10000, 20000, 30000])
    direct, land, total, major, exit_area = lengths(data, -65, limits)
    print('paths', len(total), 'max footprint', np.round(major.max(axis=0), 2))
    print('limit, paths using major, all major, equal half-price winner land, major, minor km')
    for lim, trunk in zip(limits, major.T):
        j = np.argmin(land+.5*total)
        print(lim, (trunk>0).sum(), (exit_area>=lim).sum(), *np.round([land[j], trunk[j], total[j]-trunk[j]], 2))
        if not trunk.any():
            continue
        for price in [.5, .75, 1]:
            k, cut = frontier(direct, land, total, trunk, price)
            print(' minor price, max major price, land/major/minor', price, *np.round([cut,land[k],trunk[k],total[k]-trunk[k]], 3))
    return direct, land, total, major[:, 1], exit_area


def basin(root, corners, bounds, seed, points, levels, stride):
    import rasterio
    w, s, e, n = bounds
    z = np.full(((n-s)*240, (e-w)*240), np.nan, np.float32)
    for corner in corners:
        tile = root/f'ETOPO_2022_v1_15s_{corner}_surface.tif'
        with rasterio.open(tile) as src:
            l, b, r, t = src.bounds
            left, bottom, right, top = max(w,l), max(s,b), min(e,r), min(n,t)
            win = src.window(left, bottom, right, top).round_offsets().round_lengths()
            i, j = round((n-top)*240), round((left-w)*240)
            z[i:i+int(win.height), j:j+int(win.width)] = src.read(1, window=win)
    assert np.isfinite(z).all() and z.min() > -11000
    if stride > 1:
        z = z.reshape(z.shape[0]//stride, stride, z.shape[1]//stride, stride).mean(axis=(1,3))
    step = stride/240
    y = n-(np.arange(z.shape[0])+.5)*step
    x = w+(np.arange(z.shape[1])+.5)*step
    ds = [distances(lat, lon, y[:, None], x[None, :]) for lon, lat in points]
    out = []
    for h in levels:
        labels, _ = ndimage.label(z <= h)
        a = labels[int((n-seed[1])/step), int((seed[0]-w)/step)]
        assert a > 0
        wet = labels == a
        out.append([d[wet].min() for d in ds])
    return np.array(out).T


def mouths(root, chart):
    import shapefile
    import hashlib
    for name, digest in CHECK.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    with shapefile.Reader(str(root/'ne92.zip')) as shp:
        points = {r.record.name: r.shape.points for r in shp.iterShapeRecords()
                  if r.record.name in ['Damietta Branch','Rosetta Branch','Shatt al-Arab','Indus'] and
                  min(r.shape.bbox[1], 40) < 33}
    places = [
        ('Nile west', points['Rosetta Branch'][-1]), ('Nile east', points['Damietta Branch'][0]),
        ('Shatt al-Arab', points['Shatt al-Arab'][0]), ('Indus', points['Indus'][0])]
    sites = [
        (['N45E015','N45E030'], (28,30,34,35), (31,34), places[:2]),
        (['N30E045','N45E045'], (46,22,60,32), (59,24), places[2:3]),
        (['N30E060'], (63,20,71,26), (66,21), places[3:])]
    rows = np.array([list(map(float, s.split()[:5])) for s in (root/'spratt2016.txt').read_text().splitlines()
                     if s.split() and s.split()[0].isdigit() and 45 <= int(s.split()[0]) <= 100 and int(s.split()[0])%5 == 0])
    assert len(rows) == 12
    heights = np.rint(rows[:, [1,3,4]]).astype(int)
    levels = sorted(set(heights.flat) | {0, -65, -31})
    fig, (ax, bx) = plt.subplots(1, 2, layout='constrained', figsize=(11, 4.4))
    for corners, bounds, seed, loc in sites:
        points = [p for name, p in loc]
        coarse = basin(root, corners, bounds, seed, points, levels, 4)
        fine = basin(root, corners, bounds, seed, points, [0,-31,-65], 1)
        for (name, p), c, f in zip(loc, coarse, fine):
            print(name, np.round(p, 4), 'fine 0/-31/-65', np.round(f, 2), 'coarse',
                  np.round([c[levels.index(i)] for i in [0,-31,-65]], 2))
            trips = c[np.searchsorted(levels, heights)]
            ax.plot(rows[:,0], trips[:,0], 'o-', ms=3, label=name)
            print('age, central m, central/near/far km')
            for age, h, (mid, far, near) in zip(rows[:,0], heights[:,0], trips):
                print(int(age), h, *np.round([mid, near, far], 1))
    ax.set(title='Distance from modern river mouths', ylabel='Nearest connected sea (km)', xlabel='Thousand years ago')
    ax.legend(frameon=False)
    direct, land, total, trunk, exit_area = screen(model(root, (99, 15, 113, 25)))
    prices = np.linspace(.25, 1, 101)
    cut = [frontier(direct, land, total, trunk, p)[1] for p in prices]
    bx.plot(prices, cut, color='#23466a')
    bx.fill_between(prices, 0, cut, color='#c2dfd5')
    bx.text(.63,.24,'A river route costs less',ha='center')
    bx.text(.63,.77,'Direct land benchmark costs less',ha='center')
    bx.set(title='Laos at −65 m, 10,000 km² threshold', xlim=(.25,1), ylim=(0,1),
           xlabel='Tributary cost per km relative to land', ylabel='Main channel cost per km relative to land')
    fig.savefig(chart, dpi=145)


CHECK = {
    "ETOPO_2022_v1_15s_N45E015_surface.tif": "b4983c653eeb75a5a88d0dd5887192f3416aefa211e147e17a0298404cf2d5ea",
    "ETOPO_2022_v1_15s_N45E030_surface.tif": "f4d1005d3c43defc9e33260e119e4d36ad5fc18f7d452febf13f3d6223fb4c73",
    "ETOPO_2022_v1_15s_N45E045_surface.tif": "08a1ce34d2544cc3c4d583a6fce6c853cc9080917fbd4b9a20348124edb98fc4",
    "ETOPO_2022_v1_15s_N30E045_surface.tif": "fb6d1f74de28511f1d255930e06c50c87aa6056a2969c68cdfeccfe972a1acaf",
    "ETOPO_2022_v1_15s_N30E060_surface.tif": "1ef4242fb2369ed6e20db6b4d3e02eba7a76cb3f1c2573f0b9b7daf27fad9182",
    "ne92.zip": "ded71b01870855ccfe19b51f2ec14c9bb48fae23c0e9f3c11974d426433b5c38",
    "spratt2016.txt": "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
}

if __name__ == '__main__':
    mouths(Path(sys.argv[1]), sys.argv[2])
