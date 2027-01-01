"""Minimum great circle distance to connected marine grid centres."""

import sys
from pathlib import Path
import numpy as np
from scipy.ndimage import label
import rasterio
from ostuni import ARCHIVE, windows

TILE = "ETOPO_2022_v1_15s_N45E015_surface.tif"


def distance(y, x, lat, lon):
    a, b, c, d = map(np.deg2rad, [y, x, lat, lon])
    h = np.sin((a - c) / 2) ** 2 + np.cos(a) * np.cos(c) * np.sin((b - d) / 2) ** 2
    return 12742 * np.arcsin(np.sqrt(h))


def marine(z, level, seeds):
    regions, _ = label(z <= level)
    sea = [regions[i, j] for i, j in seeds]
    assert min(sea) > 0
    return np.isin(regions, sea)


def report(root):
    dates, _ = windows(root)
    row = next(
        s
        for s in (root / ARCHIVE).read_text().splitlines()
        if s.startswith("Ostuni1_d.AG\t")
    )
    y, x = map(float, row.split("\t")[8:10])
    lines = [
        line.split() for line in (root / "spratt2016.txt").read_text().splitlines()
    ]
    grid = np.array(
        [
            [float(r[i]) for i in [0, 3, 1, 4, 7, 5, 8]]
            for r in lines
            if r and r[0] in ("27", "28", "29", "30", "31")
        ]
    )
    assert np.array_equal(grid[:, 0], np.arange(27, 32))
    with rasterio.open(root / TILE) as ds:
        assert ds.bounds == (15, 30, 30, 45) and ds.shape == (3600, 3600)
        z = ds.read(1, window=((720, 1440), (240, 960)))
        seeds = [
            (i - 720, j - 240) for i, j in [ds.index(18.5, 41.5), ds.index(17, 40)]
        ]
    assert z.min() > -10000
    lat = 42 - (np.arange(720)[:, None] + 0.5) / 240
    lon = 16 + (np.arange(720)[None, :] + 0.5) / 240
    km = distance(y, x, lat, lon)
    print(
        "Archive point",
        y,
        x,
        "modern km",
        round(float(km[marine(z, 0, seeds)].min()), 2),
    )
    for n in range(2):
        ages = sorted(
            set(t for pair in dates.values() for t in pair[n])
            | {
                t * 1000
                for t in range(28, 31)
                if min(pair[n][0] for pair in dates.values())
                < t * 1000
                < max(pair[n][1] for pair in dates.values())
            }
        )
        levels = np.array(
            [np.interp(np.array(ages) / 1000, grid[:, 0], v) for v in grid[:, 1:].T]
        )
        central = np.interp(np.mean(dates["Fu"][n]) / 1000, grid[:, 0], grid[:, 2])
        print("O", n + 1, "age envelope", min(ages), max(ages))
        for l in [levels.max(), central, levels.min()]:
            mask = marine(z, l, seeds)
            i, j = np.unravel_index(np.argmin(np.where(mask, km, np.inf)), km.shape)
            print(
                "level m, km, nearest lat lon",
                *(round(float(v), 3) for v in (l, km[i, j], lat[i, 0], lon[0, j])),
            )


if __name__ == "__main__":
    report(Path(sys.argv[1]))
