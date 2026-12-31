"""Static bathymetry scenarios on the southern Cape shelf."""

from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import rasterio
from rasterio.windows import from_bounds

R = 6371.0088


def ocean(z, h):
    wet = z <= h
    seed = np.zeros_like(wet)
    seed[-1] = wet[-1]
    return ndi.binary_propagation(seed, mask=wet)


def field(z, h, current, step):
    sea = ocean(z, h)
    land = z > h
    # Do not convert isolated depressions below the level to dry ground.
    d = ndi.distance_transform_edt(~sea, sampling=(step, step * np.cos(np.deg2rad(35))))
    return land, current & land, d


def totals(land, lost, d, w, radius):
    band = land & (d <= radius)

    def area(mask):
        return float((mask * w).sum())

    return area(lost), area(band), area(lost & band)


def grid(path, factor=1):
    with rasterio.open(path / "ETOPO_2022_v1_15s_S30E015_surface.tif") as ds:
        assert ds.shape == (3600, 3600)
        z = ds.read(1, window=from_bounds(19.5, -37.5, 26.5, -32.5, ds.transform))
        assert np.all(z > ds.nodata)
    z = z.reshape(1200 // factor, factor, 1680 // factor, factor).mean(
        (1, 3), dtype=float
    )
    rad = np.deg2rad(factor / 240)
    lat = np.deg2rad(32.5) + (np.arange(len(z)) + 0.5) * rad
    w = 2 * R**2 * rad * np.sin(rad / 2) * np.cos(lat)[:, None]
    pad = 120 // factor
    mask = np.zeros(z.shape, bool)
    mask[pad:-pad, pad:-pad] = True
    return z, w * mask, R * rad


def levels(path):
    rows = (
        s
        for s in (path / "spratt2016.txt").read_text(encoding="latin1").splitlines()
        if s and s[0].isdigit()
    )
    return {
        int(a): tuple(map(float, [b, c, d]))
        for a, b, _, c, d, *_ in map(str.split, rows)
        if a in {"88", "82", "72", "21"} or 95 <= int(a) <= 105
    }


def report(path):
    print(
        "age ka, level m, grid arcsec, radius km, drowned km2, band km2, both km2, % band drowned, % drowned beyond band"
    )
    for factor in (1, 2):
        z, w, step = grid(path, factor)
        today = ocean(z, 0)
        for age, hs in sorted(levels(path).items(), reverse=True):
            if 95 <= age <= 105 and age != 100:
                continue
            for h in hs[: 1 if factor > 1 else 3]:
                a = field(z, h, today, step)
                for radius in (1, 2, 5, 10, 20) if h == hs[0] else (1, 2, 10):
                    l, b, i = totals(*a, w, radius)
                    print(
                        age,
                        h,
                        15 * factor,
                        radius,
                        round(l),
                        round(b),
                        round(i),
                        f"{100 * i / b:.1f}",
                        f"{100 * (l - i) / l:.1f}",
                    )

        if factor == 1:
            print("100 ka central: radius, west edge E, band km2, % drowned")
            a = field(z, levels(path)[100][0], today, step)
            for radius in (1, 2, 10):
                for k in range(6):
                    _, b, i = totals(
                        *a, w * ((np.arange(w.shape[1]) - 120) // 240 == k), radius
                    )
                    print(radius, 20 + k, round(b), f"{100 * i / b:.1f}")
            print(
                "100 ka central: radius, within-band relative activity density on drowned ground required for half of activity there"
            )
            for radius in (1, 2, 5, 10):
                _, b, i = totals(*a, w, radius)
                print(radius, f"{(b - i) / i:.3f}")


def contrast(path):
    z, w, step = grid(path)
    current = ocean(z, 0)
    print(
        "age ka, level m, % drowned first km, % drowned 1-10 km, retained fraction ratio outer/inner"
    )
    for age, hs in sorted(levels(path).items(), reverse=True):
        if not 95 <= age <= 105:
            continue
        a = field(z, hs[0], current, step)
        _, b, i = totals(*a, w, 1)
        _, c, j = totals(*a, w, 10)
        p = i / b
        q = (j - i) / (c - b)
        print(
            age, hs[0], f"{100 * p:.2f}", f"{100 * q:.2f}", f"{(1 - q) / (1 - p):.2f}"
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]))
    contrast(Path(sys.argv[1]))
