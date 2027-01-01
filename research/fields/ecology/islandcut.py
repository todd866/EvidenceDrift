"""Modelled connectivity between uplands only. No artefact locations."""

from pathlib import Path
import sys
import hashlib
import numpy as np
from scipy import ndimage as ndi
import rasterio
from rasterio.warp import transform

POINTS = [(458000, 7735000), (479000, 7733000), (484000, 7732000), (477000, 7717000)]


def read(path, regional):
    with rasterio.open(path) as src:
        x, y = transform(32750, src.crs, *zip(*POINTS))
        if regional:
            assert src.crs.to_epsg() == 32750 and src.res == (30, 30)
            assert tuple(src.bounds) == (432000, 7710000, 498000, 7758000)
            z = src.read(1)
            aff = src.transform
            assert (
                hashlib.sha256(z.astype("<f4").tobytes()).hexdigest()
                == "e629448b614b4f864266741316099fd6af2448f29adf230bb1eb92094b6c8695"
            )
        else:
            assert (
                hashlib.sha256(path.read_bytes()).hexdigest()
                == "73c68ed33d08fbac252e17ba41149a70eccd9c18381754e040e32441fbd893e7"
            )
            win = src.window(116.3, -20.8, 117, -20.3).round_offsets().round_lengths()
            z = src.read(1, window=win)
            aff = src.window_transform(win)
        points = list(zip(*rasterio.transform.rowcol(aff, x, y)))
        assert np.isfinite(z).all() and z.min() > -100 and all(z[p] > 0 for p in points)
        return z, points


def check(z, points, h, conn, ocean=False):
    wet = z <= h
    if ocean:
        water, n = ndi.label(wet, ndi.generate_binary_structure(2, 3 - conn))
        ids = np.zeros(n + 1, bool)
        ids[water[0]] = True
        ids[0] = False
        wet = ids[water]
    labels, _ = ndi.label(~wet, ndi.generate_binary_structure(2, conn))
    k = labels[points[0]]
    assert k > 0
    outside = any(
        np.any(line == k)
        for line in (labels[0], labels[-1], labels[:, 0], labels[:, -1])
    )
    return tuple(labels[p] == k for p in points[1:]), outside


def cut(z, points, conn, ocean=False):
    lo, hi = -3000, 0
    assert all(check(z, points, lo / 100, conn, ocean)[0])
    assert not any(check(z, points, hi / 100, conn, ocean)[0])
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if any(check(z, points, mid / 100, conn, ocean)[0]):
            lo = mid
        else:
            hi = mid
    assert all(check(z, points, lo / 100, conn, ocean)[0])
    assert check(z, points, hi / 100, conn, ocean) == (
        (False,) * len(points[1:]),
        False,
    )
    return lo, hi


def aggregate(z, p):
    from collections import Counter

    for k in (5, 15):
        c = Counter()

        for i in range(k):
            for j in range(k):
                h, w = (np.array(z.shape) - [i, j]) // k

                a = (
                    z[i : i + h * k, j : j + w * k]
                    .reshape(h, k, w, k)
                    .mean(axis=(1, 3), dtype=float)
                )

                q = [((r - i) // k, (s - j) // k) for r, s in p]

                for lvl in [-13, -12, -11, -10, -9]:
                    flags, b = check(a, q, lvl, 1)

                    c[lvl] += int(any(flags))

        print(k, c)


def replace(z, path):
    with rasterio.open(path) as src:
        assert tuple(src.bounds) == (444000, 7720000, 486000, 7749000)
        assert src.crs.to_epsg() == 32750 and src.res == (10, 10)
        values = src.read(1)
        assert (
            hashlib.sha256(values.astype("<f4").tobytes()).hexdigest()
            == "8b28194f06e63f279dc28f758f0a61dc8021ed3ccc66c5a1254e8016dbeb4b6e"
        )
        vals = values[1::3, 1::3]
        valid = vals != src.nodata
        print("satellite centres and total", valid.sum(), valid.size)
        out = z.copy()
        part = out[300 : 300 + len(vals), 400 : 400 + vals.shape[1]]
        part[valid] = vals[valid]
        return out


def main(folder):
    for name in ["ETOPO_2022_v1_15s_S15E105_surface.tif", "grid.tif"]:
        z, points = read(folder / name, name == "grid.tif")
        print(name)
        for conn in [1, 2]:
            for ocean in [False, True]:
                print(conn, ocean, cut(z, points, conn, ocean))
        for h in [-15, -13, -12, -10, -9, 0]:
            print(h, *(int(v) for v in check(z, points, h, 1)[0]))

    aggregate(z, points)
    edited = replace(z, folder / "ten.tif")
    for conn in [1, 2]:
        print("substitution", conn, cut(edited, points, conn))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
