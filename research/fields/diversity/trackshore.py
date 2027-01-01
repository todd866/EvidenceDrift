"""Distance to Atlantic-connected water on modern relief, km."""
import hashlib
from pathlib import Path
import re
import sys
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from scipy import ndimage

HASH = {
    "ETOPO_2022_v1_15s_N45W015_surface.tif": "4accf0190b62f20c2adc1bf29bd4ee98ddd1be885745276f2476b0d941e0d195",
    "ETOPO_2022_v1_15s_N60W015_surface.tif": "195d7c9235fe4ffe3eb6271a0b3d25ad4ebc2be17b33ee8e76ce8d67fa8f41dc",
    "spratt2016.txt": "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
    "port84.txt": "d2635e98e981302b9454673b19aac9e0a3e84acdd3078a62121203825fd6dee9",
}


def sites(raw):
    for name in ['Monte Clérigo', 'Telheiro', 'Le Rozel']:
        row = re.search(name + r'[^\t]*\t([\d°′″.NW\s]+)\t(\d+)\s*±\s*(\d+)\s*ka', raw)
        coords, date, spread = row.groups()
        lat, lon = [float(d)+float(m)/60+float(s)/3600 for d, m, s in
                    re.findall(r'(\d+)°(\d+)′([\d.]+)″', coords)]
        assert 'N' in coords and 'W' in coords
        yield name, lat, -lon, int(date), int(spread)


def distances(lat, lon, y, x):
    a = np.sin(np.radians(y-lat)/2)**2
    b = np.cos(np.radians(y))*np.cos(np.radians(lat))
    return 12742*np.arcsin(np.sqrt(a+b*np.sin(np.radians(x-lon)/2)**2))


def ocean(z, h, connectivity):
    labels, _ = ndimage.label(z <= h, ndimage.generate_binary_structure(2, connectivity))
    seed = labels[len(z)//2, 0]
    assert seed
    return labels == seed


def profile(directory, lat, lon, levels):
    north = lat > 45
    bounds = (-8, 46.5, 0, 51.5) if north else (-12, 35, -7.5, 39)
    with rasterio.open(directory / next(k for k in HASH if ('N60' if north else 'N45') in k)) as src:
        w = src.window(*bounds).round_offsets().round_lengths()
        z = src.read(1, window=w)
        t = src.window_transform(w)
        assert np.isfinite(z).all() and z.min() > -11000
        x, y = t * (np.arange(z.shape[1])[None, :]+.5, np.arange(len(z))[:, None]+.5)
    d = distances(lat, lon, y, x)
    edge = min(d[[0, -1]].min(), d[:, [0, -1]].min())
    result = {}
    for h in sorted(levels):
        four, eight = [d[ocean(z, h, c)].min() for c in (1, 2)]
        direct = d[z <= h].min()
        assert direct <= eight <= four
        result[h] = four, eight, direct
    a = np.array(list(result.values()))
    assert (np.diff(a, axis=0) <= 0).all()
    print('min boundary km', round(edge, 2), 'max 4-8 and 4-any km',
          *np.round((a[:, :1]-a[:, 1:]).max(axis=0), 3))
    return {h: v[0] for h, v in result.items()}


def main(directory, chart):
    for name, digest in HASH.items():
        with (directory/name).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == digest
    stack = {int(row[0]): row[[1, 3, 4, 5]] for row in
             np.loadtxt(directory/'spratt2016.txt', skiprows=next(
                 i for i, line in enumerate((directory/'spratt2016.txt').read_text().splitlines(), 1)
                 if line.startswith('age_calkaBP')), max_rows=91)}
    ages = np.arange(69, 91)
    levels = set(range(-85, 1)).union(*(stack[a] for a in ages))
    levels.update(stack[80][0]+offset for offset in range(-15, 16, 5))
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.3), layout='constrained')
    profiles = []
    for ax, (name, lat, lon, age, spread) in zip(axes, sites((directory/'port84.txt').read_text()), strict=True):
        print(name, lat, lon, age, spread)
        p = profile(directory, lat, lon, levels)
        profiles.append(p)
        print('80 ka offsets -15,-10,-5,0,5,10,15 m km',
              *[round(p[stack[80][0]+offset], 2) for offset in range(-15, 16, 5)])
        print('0 m km', round(p[0], 2), 'integer m with 2–2.5 km',
              [h for h in range(-85, 1) if 2 <= p[h] <= 2.5])
        print('age ka | short m | short km | low level km | high level km | long km')
        data = np.array([[p[h] for h in stack[a]] for a in ages])
        for a, row in zip(ages, data):
            print(a, f'{stack[a][0]:.2f}', *(f'{x:.2f}' for x in row))
        keep = abs(ages-age) <= spread
        masks = [keep]
        if name.startswith('Monte'):
            masks.append(abs(ages-75) <= 6)
        if name == 'Le Rozel':
            masks.append((ages >= 75) & (ages <= 86))
        for mask in masks:
            v = data[mask]
            print(ages[mask][[0, -1]], 'central range, outer range, long range',
                  *np.round([v[:, 0].min(), v[:, 0].max(), v[:, 2].min(), v[:, 1].max(),
                             v[:, 3].min(), v[:, 3].max()], 2))
        ax.fill_between(ages[keep], data[keep, 2], data[keep, 1], color='#cee6ee')
        ax.plot(ages[keep], data[keep, 0], 'o-', color='#145670', ms=4)
        ax.plot(ages[keep], data[keep, 3], '--', color='#af4926')
        ax.set(title=name, xlabel='Thousand years ago', xticks=[70, 75, 80, 85, 90], ylim=(0, None))
        ax.grid(axis='y', alpha=.25)
    # Shared date and shared sea level. Worst separation from either Portuguese site.
    for j in range(4):
        gaps = []
        for age in range(77, 84):
            h = stack[age][j]
            gaps.append(profiles[2][h]-max(p[h] for p in profiles[:2]))
        print('paired 77–83 ka column', j, 'gaps km', *np.round(gaps, 3))
    axes[0].set_ylabel('Nearest ocean cell (km)')
    fig.suptitle('Atlantic access on modern relief  •  Different vertical scales', fontweight='bold')
    fig.supxlabel('Blue shows the seven-record estimate and its bounds. Dashed lines use five records.', fontsize=10)
    fig.savefig(chart, dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
