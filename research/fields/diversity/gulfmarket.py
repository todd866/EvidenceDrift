"""Where could cargo change hands with little detour? Synthetic terminals."""
import hashlib
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from scipy import ndimage
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from trackshore import distances

# Coordinates are search targets. Each terminal snaps to coastal dry ground.
PORTS = {'Aegean': (37, 27), 'Cyrenaica': (32, 22), 'Horn': (11, 51),
         'East Africa': (1, 44), 'Gujarat': (22, 69), 'Malabar': (11, 76)}
HUBS = {'Nile': (31, 31), 'Levant': (33, 35), 'Red Sea': (27, 35),
        'Lower Mesopotamia': (31, 47), 'Hormuz': (26, 56), 'Aden': (13, 45),
        'Gulf interior': (27, 52), 'Oman': (23, 58)}


def grid(root):
    path = root/'earth.grd'
    assert hashlib.sha256(path.read_bytes()).hexdigest() == 'bf61348f617ae6c3d6df4f71192362f6eae6861eccabaa0c0334bf3686de8ec9'
    with rasterio.open(path) as src:
        assert src.shape == (1080, 2160)
        z = src.read(1)*src.scales[0]+src.offsets[0]
    return z[270:570, 1170:1590]


def travel_costs(z, h, price, handling, radius, ports=PORTS, rivers=None, inland=()):
    r, c = np.indices(z.shape)
    lat, lon = 45-(r+.5)/6, 15+(c+.5)/6
    label, _ = ndimage.label(z <= h)
    def at(y, x):
        return label[int((45-y)*6), int((x-15)*6)]
    seeds = [at(34, 20), at(10, 65), at(20, 38)]
    assert min(seeds) > 0
    sea = np.isin(label, seeds)
    shore = ndimage.binary_dilation(sea) & (z > h)
    available = (z > h) | (sea & (ndimage.distance_transform_edt(sea) <= radius))
    def near(point):
        return distances(*point, lat, lon)
    ids = np.array([np.where(shore, near(p), np.inf).argmin() for p in ports.values()])
    assert len(set(ids)) == 6
    ids = np.r_[ids, np.array([np.where(z > h, near(p), np.inf).argmin() for p in inland], int)]
    edges = []
    for dr, dc in ((1, 0), (0, 1), (1, 1), (1, -1)):
        i, j = np.where(available & (r+dr<len(r)) & (c+dc>=0) & (c+dc<z.shape[1]))
        k, l = i+dr, j+dc
        good = available[k,l]
        if dr and dc:
            # Do not let diagonal water edges cross a dry isthmus (or vice versa).
            good &= (sea[i,j] != sea[k,l]) | (available[i,l] & (sea[i,l]==sea[i,j])) | (available[k,j] & (sea[k,j]==sea[i,j]))
        cost = distances(lat[i,j],lon[i,j],lat[k,l],lon[k,l])
        cost *= 1+(price-1)*(sea[i,j].astype(float)+sea[k,l])/2
        if rivers is not None:
            both = rivers[i,j] & rivers[k,l] & ~sea[i,j] & ~sea[k,l]
            cost[both] *= .25
        cost += handling*(sea[i,j] != sea[k,l])
        edges.append((cost[good], (i*z.shape[1]+j)[good], (k*z.shape[1]+l)[good]))
    vals, rows, cols = [np.concatenate(t) for t in zip(*edges)]
    graph = csr_matrix((vals,(rows,cols)), shape=(z.size,z.size))
    costs = dijkstra(graph, directed=False, indices=ids)
    return costs, lat, lon, sea, ids


def network(z, h, price, handling, radius, ports=PORTS, rivers=None):
    costs, lat, lon, sea, ids = travel_costs(z, h, price, handling, radius, ports, rivers)
    a, b = np.where(np.triu(np.arange(6)[:,None]//2 != np.arange(6)//2, 1))
    base = costs[a,ids[b]]
    assert np.isfinite(base).all()
    excess = (costs[a]+costs[b])/base[:,None]-1
    assert excess.min() >= -1e-8
    excess[:,z.ravel() <= h] = np.inf
    return excess, lat, lon, sea, ids, a, b


def best(excess, mask, weights):
    v = np.average(excess, axis=0, weights=weights)
    idx = np.where(mask.ravel(), v, np.inf).argmin()
    assert np.isfinite(v[idx])
    return idx, v[idx]


def river_mask(root, z):
    import shapefile
    from rasterio.features import rasterize
    assert hashlib.sha256((root/'ne92.zip').read_bytes()).hexdigest() == 'ded71b01870855ccfe19b51f2ec14c9bb48fae23c0e9f3c11974d426433b5c38'
    with shapefile.Reader(str(root/'ne92.zip')) as rivers:
        features = [r.shape.__geo_interface__ for r in rivers.iterShapeRecords()
                    if r.record.name in {'Nile','Rosetta Branch','Damietta Branch','Tigris',
                    'Euphrates','Al Furat','Shatt al-Arab','Indus'}]
    river = rasterize(features, out_shape=z.shape, transform=rasterio.transform.from_origin(15,45,1/6,1/6),
                      all_touched=True).astype(bool)
    return river


def extend(river):
    from rasterio.features import rasterize
    mask = river.copy()
    line = dict(type="LineString", coordinates=[(48.53,29.96),(50,28.5),(52,27.5),(54,26.5),(56.4,26.4)])
    mask |= rasterize([line], out_shape=mask.shape, transform=rasterio.transform.from_origin(15,45,1/6,1/6),
                      all_touched=True).astype(bool)
    return mask


def main(root, chart):
    z = grid(root)
    river = river_mask(root,z)
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.7), layout='constrained')
    for h in [-31, -65, -85]:
        for price, fee, radius in [(.25, 30, 3), (.5, 30, 3), (1, 30, 3), (.5, 0, 3), (.5, 30, 30)]:
            ex, lat, lon, sea, ids, a, b = network(z, h, price, fee, radius)
            masks = [distances(*pt, lat, lon)<=150 for pt in HUBS.values()]
            print('level price handling radius',h,price,fee,radius)
            default = (price, fee, radius) == (.5, 30, 3)
            if default:
                print('ports', np.round(np.c_[lat.ravel()[ids],lon.ravel()[ids]], 2).tolist())
            for factor in ([1, 4, 16] if default else [1]):
                weights = np.where((a<2)&(b>=4), factor, 1)
                idx, v = best(ex, z>h, weights)
                entries = [best(ex,m,weights) for m in masks]
                print('east-west weight, best lat lon %, named %',factor, *np.round([lat.flat[idx],lon.flat[idx],100*v], 2),
                      np.round([100*r[1] for r in entries],1))
                if default and factor==1:
                    for k in range(6):
                        keep = (a!=k)&(b!=k)
                        ix, val = best(ex[keep],z>h,np.ones(keep.sum()))
                        print('drop',k,*np.round([lat.flat[ix],lon.flat[ix],100*val],2))
                    print('within 10% at named optima', [int((ex[:,j]<=.1).sum()) for j,_ in entries])
                    ax = axes[[-31,-65,-85].index(h)]
                    im = ax.imshow(100*ex.mean(axis=0).reshape(z.shape), extent=(15,85,-5,45), vmin=0,vmax=75,
                                   cmap='viridis_r', interpolation='nearest')
                    ax.set_facecolor('#e4e9ef')
                    ax.scatter(lon.flat[idx],lat.flat[idx],marker='*',c='white',edgecolors='black',s=130)
                    ax.contour(lon,lat,sea,levels=[.5],colors='#475464',linewidths=.35)
                    ax.set(xlim=(22,63),ylim=(9,40),title=f'Sea level {h} m',xlabel='Longitude (°E)')
        for tag, mask in [('modern',river), ('extended',extend(river))]:
            ex, lat, lon, sea, ids, a, b = network(z,h,.5,30,3,rivers=mask)
            for factor in [1,4,16]:
                weights = np.where((a<2)&(b>=4), factor, 1)
                idx, v = best(ex,z>h,weights)
                print(tag, factor, *np.round([lat.flat[idx],lon.flat[idx],100*v], 2),
                      np.round([100*best(ex,m,weights)[1] for m in masks],1))
        for tag, replacements in [
            ('northAfrica', {'Horn': (24, 36), 'East Africa': (18, 38)}),
            ('nearIndia', {'Gujarat': (24, 67), 'Malabar': (25, 62)}),
            ('easternMed', {'Aegean': (36, 36), 'Cyrenaica': (31, 33)}),
            ('allNear', dict(zip(PORTS, [(36,36),(31,33),(24,36),(18,38),(24,67),(25,62)])))]:
            ex, lat, lon, sea, ids, a, b = network(z,h,.5,30,3,PORTS | replacements)
            idx, v = best(ex,z>h,np.ones(len(a)))
            print(tag, 'best lat lon %, named %', *np.round([lat.flat[idx],lon.flat[idx],100*v], 2),
                  np.round([100*best(ex,m,np.ones(len(a)))[1] for m in masks],1))
    axes[0].set_ylabel("Latitude (°N)")
    fig.colorbar(im,ax=axes,orientation='horizontal',shrink=.55,label='Mean added journey cost (%)')
    fig.suptitle('Cost of routing all 12 exchanges through one place  •  Stars mark minima')
    fig.savefig(chart,dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]),sys.argv[2])
