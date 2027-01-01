"""Minimum water surface connecting Gulf cells to the Gulf of Oman."""
import hashlib
from pathlib import Path
import re
import sys
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from scipy import ndimage
from skimage.morphology import reconstruction
from trackshore import distances

HASH = {
    "ETOPO_2022_v1_15s_N30E045_surface.tif": "fb6d1f74de28511f1d255930e06c50c87aa6056a2969c68cdfeccfe972a1acaf",
    "ETOPO_2022_v1_15s_N30E045_surface_sid.tif": "d93697c1fbab5e41a3f6cf1e58ad3066763bd647d219cb0099231cac6fd635f7",
    "spratt2016.txt": "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
    "112759.tab": "6de28cf92c3669ece434128e137325756f5b8b3da732101ecf6c37751a600025",
    "112760.tab": "612c077837e7bc50682a31f117a934b48c482c9785c6abd2ce6143fc2f984870",
    "112761.tab": "0fad827df8fb3bb8f41fd15c4bca9daa785a7422caeea1e4e05e63b8ef282b4b",
}


def spill(z, start, neighbors):
    cap = np.full_like(z, z.max())
    cap[start] = z[start]
    return reconstruction(cap, z, method='erosion',
                          footprint=ndimage.generate_binary_structure(2, neighbors))


def terrain(root):
    for key, digest in HASH.items():
        assert hashlib.sha256((root/key).read_bytes()).hexdigest() == digest
    with rasterio.open(root/next(iter(HASH))) as src:
        z = src.read(1, window=src.window(48, 23, 60, 30))
    assert z.shape == (1680, 2880) and np.isfinite(z).all() and z.min() > -10000
    return z


def audit(root, chart):
    raw = terrain(root)
    stack = {int(s.split()[0]): np.array(s.split()[1:6], float)[[0, 2, 3, 4]] for s in
             (root/'spratt2016.txt').read_text().splitlines() if s.split() and s.split()[0].isdigit()}
    for scale, nb in [(4, 1), (4, 2), (1, 2), (1, 1)]:
        z = raw.reshape(1680//scale, scale, 2880//scale, scale).mean(axis=(1,3))
        y = 30-(np.arange(len(z))+.5)*scale/240
        x = 48+(np.arange(z.shape[1])+.5)*scale/240
        seed = (1440//scale, 2640//scale)
        assert z[seed] < -120
        wet = spill(z, seed, nb)
        assert np.all(wet >= z)
        print('arcsec, neighbours', scale*15, nb*4, 'first connection west of 56 to 50 E, metres')
        print([round(float(wet[:, x < k].min()), 3) for k in range(56, 49, -1)])
    gate = wet[:, x < 54].min()
    with rasterio.open(root/next(k for k in HASH if k.endswith('sid.tif'))) as src:
        sid = src.read(1, window=src.window(48, 23, 60, 30))
    for height in [gate-1, gate, -65]:
        lab, _ = ndimage.label(z <= height)
        assert lab[seed] and np.array_equal(lab == lab[seed], wet <= height)
    print('source IDs along newly reached ocean', np.unique(sid[(wet > gate-1) & (wet <= gate)]))
    for key in sorted(k for k in HASH if k.endswith('.tab')):
        name, lat, lon, level = re.search(
            r'Event\(s\):\s+(\w+).*?LATITUDE: ([\d.]+).*?LONGITUDE: ([\d.]+).*?ELEVATION: (-[\d.]+)',
            (root/key).read_text()).groups()
        i, j = abs(y-float(lat)).argmin(), abs(x-float(lon)).argmin()
        dc = distances(float(lat), float(lon), y[:, None], x[None, :])
        print("nearest cell at least as deep km", round(dc[z<=float(level)].min(), 3))
        print(name, 'sid', sid[i,j], 'reported, grid, spill, 5x5 range', level,
              *np.round([z[i,j], wet[i,j], z[i-2:i+3,j-2:j+3].min(), z[i-2:i+3,j-2:j+3].max()], 2))
    age = np.arange(45, 101)
    h = np.stack([stack[t] for t in age])
    for offset in [-10, -5, 0, 5, 10]:
        print('offset', offset, 'connected central lower upper alternate', (h+offset >= gate).sum(axis=0))
    print('disconnected central ka', age[h[:,0] < gate])
    print('postglacial age, central height, western limit')
    for t in range(16, 8, -1):
        print(t, stack[t][0], round(x[(wet <= stack[t][0]).any(axis=0)].min(), 3))
    d = distances(29.9612, 48.5318, y[:, None], x[None, :])
    print('height, any low cell, marine distance km, isolated deep area km2 west of 55')
    area = (np.pi*6371/43200)**2*np.cos(np.radians(y))
    for height in [-85, gate-1, gate, -80, -75, -70, -65, -31]:
        isolated = (z <= height) & (wet > height) & (x < 55)
        print(round(float(height), 3), *np.round([d[z<=height].min(), d[wet<=height].min(),
                                                    area @ isolated.sum(axis=1)], 2))
    fig, axes = plt.subplots(2, 1, figsize=(9, 6), layout='constrained')
    for ax, height in zip(axes, [gate-1, gate]):
        frame = np.select([wet <= height, z <= height], [2, 1], 0)
        from matplotlib.colors import ListedColormap
        ax.imshow(frame, extent=(48, 60, 23, 30), cmap=ListedColormap(['#f3ead4','#c77036','#245b7e']),
                  vmin=0, vmax=2, interpolation='nearest', aspect=1.1)
        ax.set(xlim=(50, 58), ylim=(24, 29), title=f'Water surface {height:.0f} m', ylabel='Latitude (°N)')
    axes[1].set_xlabel('Longitude (°E)')
    fig.suptitle('Blue connects to the ocean    •    Orange lies below the surface but is isolated')
    fig.savefig(chart, dpi=145)


if __name__ == '__main__':
    audit(Path(sys.argv[1]), sys.argv[2])
