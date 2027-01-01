"""Tam Pà Ling distance to ocean-connected relief and chronology audit."""
import hashlib
import io
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from scipy import ndimage
from trackshore import distances

HASH = {
    "ETOPO_2022_v1_15s_N15E090_surface.tif": "75795dd4a787b996698fe8efa717cd0d06b869dde4cf3c99e9ff3abb58457125",
    "ETOPO_2022_v1_15s_N15E105_surface.tif": "d2cb7e439d3d85805ea9f55f5c873286e73c63dcb8de6e2b3e16fb6e8882cbd0",
    "ETOPO_2022_v1_15s_N30E090_surface.tif": "1137f43b1420917ed5771aa8cd9acbf9060efa73393d4bc422b7aaca84499df5",
    "ETOPO_2022_v1_15s_N30E105_surface.tif": "00c261fe202e85fa20946c40f113024101784d3c555a2112774d54b404d5f0ea",
    "spratt2016.txt": "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
    "tpl90.txt": "3119954656569be79d61d110bb41d182cec722040e3545a3ef3e3cc24c5b25e4",
    "tpl5.zip": "3776b5546ed78b4fd134a82eacf04792be41ba570be7d6cd663f894cf3715716",
}
LAT, LON = 20+12/60+31.4/3600, 103+24/60+35.2/3600


def chronology(root):
    paper = ' '.join((root/'tpl90.txt').read_text().split())
    with zipfile.ZipFile(root/'tpl5.zip') as archive:
        with zipfile.ZipFile(io.BytesIO(archive.read('Oxcal Code for TPL.docx'))) as doc:
            code = ''.join(ET.fromstring(doc.read('word/document.xml')).itertext())
    counts = [code.count(t+'(') for t in ('Phase', 'Date', 'Before', 'After')]
    print('Phases, dates, before, after:', counts)
    assert sum(counts[1:]) == 33
    assert 'US-ESR teeth 1/US teeth 1 are results for TPL-73 and US teeth 2 is result for TPL-74' in paper
    assert 'TPL-74 underwent ESR measurements' in paper
    print('Tooth | table age | phase | model name | mean years | sigma years')
    for num, block in re.findall(r'Phase\("OSL(\d+)"\)(.*?)Boundary', code):
        for label, age, sd in re.findall(r'Date\("([^"]*teeth [12])", N\(calBP\((\d+)\),\s*(\d+)', block):
            if 'ESR' in label:
                tooth = 'TPL-74'
                assert '84 ± 8 kyr' in paper and age == '84000'
            else:
                tooth, = re.findall(r'(TPL-7[34]) [^ ]+ [56] [\d.]+ \+ [^ ]+ '+str(int(age)//1000)+r' \+', paper)
            print(tooth, int(age)//1000, num, label, age, sd)
    old, so, young, sy = map(int, re.search(
        r'human material extending .*?from (\d+) ± (\d+) to (\d+) ± (\d+) ka', paper).groups())
    print('endpoint separations (ka) min centre max', old-so-young-sy, old-young, old+so-young+sy)


def relief(root):
    parts = []
    for key in sorted(k for k in HASH if k.endswith('.tif')):
        with rasterio.open(root/key) as src:
            win = src.window(max(96, src.bounds.left), max(13, src.bounds.bottom),
                             min(115, src.bounds.right), min(28, src.bounds.top))
            parts.append(src.read(1, window=win.round_offsets().round_lengths()))
    z = np.vstack([np.hstack(parts[2:]), np.hstack(parts[:2])])
    assert z.shape == (3600, 4560) and z.min() > -11000
    y = 28-(np.arange(z.shape[0])+.5)/240
    x = 96+(np.arange(z.shape[1])+.5)/240
    d = distances(LAT, LON, y[:, None], x[None, :])
    return z, d, x, y


def nearest(z, d, h, connectivity):
    wet = z <= h
    labels, _ = ndimage.label(wet, ndimage.generate_binary_structure(2, connectivity))
    seed = labels[-1, -1]
    assert seed
    idx = np.argmin(np.where(labels == seed, d, np.inf))
    return np.unravel_index(idx, d.shape)


def main(root, chart):
    for k, digest in HASH.items():
        assert hashlib.sha256((root/k).read_bytes()).hexdigest() == digest
    chronology(root)
    z, d, x, y = relief(root)
    print('edge minimum km', round(min(d[:, [0, -1]].min(), d[[0, -1]].min()), 2))
    stack = {int(row[0]): row[[1, 3, 4, 5]] for row in np.loadtxt(
        io.StringIO('\n'.join(line for line in (root/'spratt2016.txt').read_text().splitlines()
                               if re.match(r'^\d+\s', line))), max_rows=87)}
    ages = np.arange(30, 87)
    # Round outwards to bounding integer heights.
    levels = np.array([stack[t] for t in ages])
    assert levels.max() <= 0
    values = {}
    print('level m, nearest km, latitude, longitude')
    for h in sorted({0, -120} | set(np.floor(levels).flat) | set(np.ceil(levels).flat)):
        i, j = nearest(z, d, h, 1)
        values[h] = d[i, j]
        print(int(h), round(d[i, j], 2), round(y[i], 4), round(x[j], 4))
        if h in (0, -120, -60, -30):
            print('8-neighbour km', round(d[nearest(z, d, h, 2)], 2))
    assert np.all(np.diff(list(values.values())) <= 0)
    near = np.vectorize(values.get)(np.ceil(levels))
    far = np.vectorize(values.get)(np.floor(levels))
    for lo, hi in [(30, 86), (39, 77), (67, 73), (68, 86), (70, 70), (77, 77)]:
        m = (ages >= lo) & (ages <= hi)
        print(lo, hi, 'central, outer, alternate km',
              *[round(v, 2) for col1, col2 in [(0, 0), (2, 1), (3, 3)]
                for v in (near[m, col1].min(), far[m, col2].max())])
    assert max(values.values()) < min(d[:, [0, -1]].min(), d[[0, -1]].min())
    for speed in [.05, .2, 1, 5]:
        # Use a fixed coastal founder location at sea level at departure.
        # Each candidate time is an integer ka, ending by TPL 6 presence.
        for end in [67, 70, 73]:
            for wait in [0, 5]:
                elapsed = (ages-end-wait)*1000
                print('speed/end/wait, youngest feasible central and outer ka', speed, end, wait,
                      *[min(ages[elapsed*speed >= arr], default='>86')
                        for arr in (far[:, 0], near[:, 2], far[:, 1])])
    fig, ax = plt.subplots(figsize=(9, 4), layout='constrained')
    ax.fill_between(ages, near[:, 2], far[:, 1], color='#c8e8ec', label='Global level bounds')
    ax.fill_between(ages, near[:, 0], far[:, 0], color='#186284', label='Central estimate, metre bracket')
    ax.plot(ages, near[:, 0], lw=1, color='#186284')
    ax.axhline(values[0], ls='--', color='#834021', label='Present relief at 0 m')
    ax.axvspan(67, 73, color='#cc8923', alpha=.22, label='TPL 6 age window')
    ax.set(title='Tam Pà Ling to the nearest connected sea on modern terrain',
           xlabel='Thousand years ago', ylabel='Straight-line distance (km)')
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.18), ncol=2, frameon=False)
    fig.savefig(chart, dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
