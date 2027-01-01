"""Cro-Magnon and two candidate marine shell types across occupation sites."""

import hashlib
import sys
from pathlib import Path

import numpy as np
import openpyxl
import rasterio

from beadmap import book
from hubcoast import distance, sphere


def km(p, q):
    return 12742 * np.arcsin(
        np.clip(np.linalg.norm(sphere(p) - sphere(q), axis=1) / 2, 0, 1)
    )


def norm(x):
    return x.strip().lower().replace("ñ", "n")


def flags(x):
    return tuple(t in str(x).lower() for t in ("littorea", "lapillus"))


def fine(root, c, sites, alt, chart, series):
    import matplotlib.pyplot as plt
    from scipy import ndimage
    from scipy.spatial import cKDTree

    parts = []
    for lat, digest in [
        (60, "195d7c9235fe4ffe3eb6271a0b3d25ad4ebc2be17b33ee8e76ce8d67fa8f41dc"),
        (45, "4accf0190b62f20c2adc1bf29bd4ee98ddd1be885745276f2476b0d941e0d195"),
    ]:
        p = root / f"ETOPO_2022_v1_15s_N{lat}W015_surface.tif"
        assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
        with rasterio.open(p) as ds:
            assert ds.bounds == (-15, lat - 15, 0, lat) and ds.shape == (3600, 3600)
            parts.append(
                ds.read(1)[-960:, -1920:] if lat == 60 else ds.read(1)[:960, -1920:]
            )
    z = np.vstack(parts)
    assert z.min() > -10000
    print(
        "Biscay window | Cro km | 7 matrix km range | >200 | same seven alternate km range | >200"
    )
    fig, ax = plt.subplots(figsize=(8, 4.7))
    ax.set_facecolor("#f4f1e9")
    grid = {}
    for level in (0, *range(-80, -136, -5)):
        labels, _ = ndimage.label(z <= level, np.ones((3, 3)))
        assert labels[960, 1] > 0
        wet = labels == labels[960, 1]
        i, j = np.where(wet & ~ndimage.binary_erosion(wet, border_value=1))
        shore = np.column_stack([49 - (i + 0.5) / 240, -8 + (j + 0.5) / 240])
        p = np.vstack([c, sites, alt])
        chord, index = cKDTree(sphere(shore)).query(sphere(p))
        d = 12742 * np.arcsin(chord / 2)
        assert np.all(
            (shore[index, 0] > 41.1)
            & (shore[index, 0] < 48.9)
            & (shore[index, 1] > -7.9)
            & (shore[index, 1] < -0.1)
        )
        grid[level] = d[0]
        x, y = np.split(d[1:], 2)
        print(
            level,
            round(d[0], 1),
            round(x.min(), 1),
            round(x.max(), 1),
            sum(x > 200),
            round(y.min(), 1),
            round(y.max(), 1),
            sum(y > 200),
        )
        if level in (0, -100):
            ax.contourf(
                np.arange(1920) / 240 - 8 + 0.5 / 240,
                49 - (np.arange(1920) + 0.5) / 240,
                wet.astype(float),
                levels=[0.5, 1.5],
                colors=["#c8dede" if level == 0 else "#27717d"],
            )
        if level == -100:
            ax.plot(
                [shore[index[0], 1], c[0, 1]],
                [shore[index[0], 0], c[0, 0]],
                "--",
                color="#6d342b",
                lw=1.6,
            )
            ax.text(
                -0.5,
                45.13,
                f"{d[0]:.0f} km",
                ha="center",
                color="#6d342b",
                weight="bold",
            )
    ax.scatter(
        sites[:, 1],
        sites[:, 0],
        s=56,
        color="#ed8a38",
        edgecolors="white",
        label="Seven occupation entries",
    )
    ax.scatter(
        c[:, 1],
        c[:, 0],
        marker="*",
        s=165,
        color="#702b24",
        label="Cro-Magnon",
        zorder=5,
    )
    ax.text(-4.35, 45.22, "Bay of Biscay", color="white", size=13)
    ax.text(-4.35, 44.95, "Water at −100 m", color="white")
    ax.text(1.3, 44.86, "Cro-Magnon", color="#702b24")
    ax.text(
        -4.2, 43.04, "Light blue shows shelf exposed at −100 m", color="#204551", size=9
    )
    ax.set(
        xlim=(-4.5, 3),
        ylim=(42.8, 47),
        aspect=1.414,
        xlabel="Longitude (°E)",
        ylabel="Latitude (°N)",
    )
    ax.set_title(
        "Seven inland shell records cluster around Cro-Magnon",
        loc="left",
        weight="bold",
        pad=12,
    )
    ax.legend(loc="upper right", fontsize=8)
    from beadtime import Y, calibrate, curve

    sea = curve(
        root,
        "marine20",
        "3ce3741050016b6febeced357c334df39cf75356c28d4ae8e1c935be5ee3f168",
    )
    print(
        "offset, lag after death, age-weighted Cro km by global curve central / lower / upper"
    )
    for dr in [-500, 0, 500]:
        p = calibrate(sea, 27680, 270, dr)
        for lag in (0, 1000):
            estimates = []
            for col in (1, 3, 4):
                levels = 5 * np.rint(
                    np.interp((Y - lag) / 1000, series[:, 0], series[:, col]) / 5
                )
                values = np.array([grid.get(h, np.nan) for h in levels])
                ok = np.isfinite(values) & (levels < 0)
                assert p[ok].sum() > 0.99999
                estimates.append(round(float(np.average(values[ok], weights=p[ok])), 1))
            print(dr, lag, *estimates)
    fig.tight_layout()
    fig.savefig(chart, dpi=165)


def contrast(shells, ivory):
    """Shell to ivory ratio relative to two shells per twelve pendants."""
    return (shells * 12) / (ivory * 2)


def counts():
    # Baker et al. (2022), materials by institution and Table 6, L. littorea.
    analysed = sum([27, 18, 21, 30, 28])
    located = sum([27, 39, 28, 29, 2, 30, 21, 10])
    assert analysed == 124 and located == 186
    print("Cro vs Pataud level 5: relative shell/ivory ratio")
    for label, s, i in [
        ("located", located, 3),
        ("analysed", analysed, 3),
        ("omit disputed collection", analysed - 21, 3),
        ("one shell bundle", 1, 3),
        ("bundle and double ivory", 1, 6),
    ]:
        print(label, s, i, contrast(s, i))


def main(root, chart):
    counts()
    for n, h in [
        (
            "b763.xlsx",
            "8c3d7ff16147a1958c7744bce48859b344632dd64a31f7b58db6bec130933c6f",
        ),
        (
            "b765.xlsx",
            "a9c93bd3fa254ac5a648637f58ed5f79a86fa7749f7d50fb55d9a3691788a0db",
        ),
        (
            "earth68.grd",
            "b881500f34739b844658ecb00ce86d9352f9a2a45a1e88f26b914d496ea1b38e",
        ),
        (
            "spratt2016.txt",
            "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
        ),
    ]:
        if hashlib.sha256((root / n).read_bytes()).hexdigest() != h:
            raise ValueError(n)

    def table(i):
        return list(
            openpyxl.load_workbook(
                root / f"b76{i}.xlsx", read_only=True, data_only=True
            ).active.values
        )

    h, *a = book(root, 4)["Occupation_Full"].values
    codes = dict(table(3))
    assert [codes[h[k]] for k in (70, 94)] == ["L. littorea", "Nucella lapillus"]
    b = {norm(x[0]): x for x in table(5)[1:] if x[0]}
    assert len(a) == len(b) == 97
    mask = np.array([[x[70], x[94]] for x in a], bool)
    g = np.array([x[2:4] for x in a], float)
    cro = next(x for x in book(root, 6).active.values if x[0] == "Cro-Magnon")
    c = np.array([cro[4:6]], float)
    geo = np.vstack([g, c])
    series = np.array(
        [
            list(map(float, r.split()[:5]))
            for r in (root / "spratt2016.txt").read_text().splitlines()
            if r.split() and r.split()[0].isdigit()
        ]
    )
    for age in cro[8], cro[7]:
        print(
            age,
            "central, lower, upper m",
            *[
                round(float(np.interp(age / 1000, series[:, 0], series[:, i])), 1)
                for i in [1, 3, 4]
            ],
        )
    with rasterio.open(root / "earth68.grd") as ds:
        z = ds.read(1) * ds.scales[0] + ds.offsets[0]
    radius = km(g, c)
    anytype = mask.any(axis=1)
    assert {k for k, x in b.items() if any(flags(x[7]))} <= {
        norm(x[0]) for i, x in enumerate(a) if anytype[i]
    }
    print(
        "site | matrix L N | literal description L N | coordinate shift km | from Cro-Magnon km | date overlap"
    )
    for i in np.flatnonzero(anytype):
        x = b[norm(a[i][0])]
        shift = km(g[i : i + 1], np.array([x[1:3]], float))[0]
        overlap = (
            "unknown"
            if not isinstance(x[4], int)
            else "yes"
            if x[4] >= cro[8] and x[5] <= cro[7]
            else "no"
        )
        print(
            a[i][0].strip(),
            *map(int, mask[i]),
            *map(int, flags(x[7])),
            round(shift),
            round(radius[i]),
            overlap,
        )
    print("level | Cro km | near <=100, 100-200, >200 km: positive / total | both >200")
    alt = np.array([b[norm(x[0])][1:3] for i, x in enumerate(a) if anytype[i]], float)
    for level in (0, -80, -100, -120):
        d = distance(z, level, geo, True)
        bins = np.searchsorted([100, 200], d[:-1])
        print(
            level,
            round(d[-1]),
            *[f"{sum((bins == k) & anytype)}/{sum(bins == k)}" for k in range(3)],
            sum((bins == 2) & mask.all(axis=1)),
        )
        if level == -100:
            far = bins == 2
            chosen = far[anytype]
            alt_d = distance(z, level, alt, True)
            for coords, ds in [(g[anytype], d[:-1][anytype]), (alt, alt_d)]:
                print(
                    "positive >200 km, also within 20 and 50 km of Cro",
                    sum(ds > 200),
                    *[sum((ds > 200) & (km(coords, c) <= v)) for v in (20, 50)],
                )
            print(
                "positive >150,175,200,225,250 km",
                *[sum(anytype & (d[:-1] > v)) for v in (150, 175, 200, 225, 250)],
            )
            for start, end in [(30396, 31509), (31126, 32752), (31324, 32666)]:
                rows = [b[norm(a[i][0])] for i in np.flatnonzero(far & anytype)]
                known = [x for x in rows if isinstance(x[4], int)]
                print(
                    start,
                    end,
                    "known",
                    len(known),
                    "overlap",
                    [x[0].strip() for x in known if x[4] >= start and x[5] <= end],
                )

            print(
                "far positive distances km",
                sorted(round(v) for v in d[:-1][far & anytype]),
            )
            print(
                "radius | all inside | positive inside | far positives inside | far positive / total outside"
            )
            for r in (20, 30, 50, 100):
                near = radius <= r
                print(
                    r,
                    sum(near),
                    sum(near & anytype),
                    sum(near & far & anytype),
                    f"{sum(~near & far & anytype)}/{sum(~near & far)}",
                )
            print(
                "far positives outside 50 km",
                [
                    (a[i][0], round(d[i]))
                    for i in np.flatnonzero((radius > 50) & far & anytype)
                ],
            )

    fine(root, c, g[anytype][chosen], alt[chosen], chart, series)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
