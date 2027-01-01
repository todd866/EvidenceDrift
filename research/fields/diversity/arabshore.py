"""Exposure of former coastal land near Dibab, Oman. Heights in metres."""

import sys
import rasterio
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from gulfmargin import inputs, sphere

# Pavlopoulos et al. (2023), Table 1 rows 1–3 and Table 2 row 3.
# ka, 1 SD, elevation, reported global sea level, printed uplift rate.
T1 = {
    "DCalc-2": (19.73, 0.50, 4.13, -117.6, 6.16),
    "Dibab-1": (30.70, 0.12, 4.94, -103.5, 3.53),
    "DCalc-1": (40.64, 0.28, 4.13, -79.8, 2.06),
    "DCALC1_OSL": (45.72, 4.08, 4.94, -76, 1.77),
}
CENTER = (23.10, 59.03)


def source(root):
    z, levels = inputs(root)
    series = np.array(
        [
            list(map(float, row.split()[:9]))
            for row in (root / "spratt2016.txt").read_text().splitlines()
            if row.split() and row.split()[0].isdigit() and int(row.split()[0]) <= 80
        ]
    )
    assert np.array_equal(series[:, 0], np.arange(81))
    return z, levels, series


def scenarios(t):
    return [
        0,
        0.5 * t,
        1.3 * t,
        min(t, 45.72) * 80.94 / 45.72 + 0.5 * max(0, t - 45.72),
        1.77 * t,
        2.06 * t,
    ]


def region(z, q=1, center=CENTER):
    # One-degree crop. Offshore seed NE, mainland SW.
    north = round(center[0] + 0.5, 1)
    west = round(center[1] - 0.5, 1)
    i, j = round((30 - north) * 240), round((west - 47) * 240)
    g = z[i : i + 240, j : j + 240].reshape(240 // q, q, 240 // q, q).mean(axis=(1, 3))
    lat = north - (np.arange(len(g)) + 0.5) * q / 240
    lon = west + (np.arange(len(g)) + 0.5) * q / 240
    pts = np.stack(np.meshgrid(lat, lon, indexing="ij"), axis=-1).reshape(-1, 2)
    xy = sphere(pts)
    km = 12742 * np.arcsin(np.linalg.norm(xy - sphere(np.array([center])), axis=1) / 2)
    area = (6371 * np.pi * q / 43200) ** 2 * np.cos(np.radians(pts[:, 0]))
    dy, dx = np.gradient(g, 6371000 * np.pi * q / 43200)
    slope = np.degrees(np.arctan(np.hypot(dy, dx / np.cos(np.radians(lat[:, None])))))
    return g, xy, km, area, slope.ravel()


def component(a, seed):
    lab, _ = ndi.label(a)
    assert lab[seed] > 0
    return lab == lab[seed]


def exposure(grid, h, radius=30):
    g, xy, km, area, slope = grid
    ocean = component(g <= h, (0, -1))
    mainland = component(g > h, (-1, 0))
    rim = ocean & ~ndi.binary_erosion(ocean, border_value=1)
    dry = (km <= radius) & mainland.ravel()
    dist = 12742 * np.arcsin(cKDTree(xy[rim.ravel()]).query(xy[dry])[0] / 2)
    rows = []
    for width in [2, 10]:
        for limit in [90, 5]:
            valid = (dist <= width) & (slope[dry] <= limit)
            a = area[dry][valid]
            kept = a[g.ravel()[dry][valid] > 0].sum()
            rows.append((a.sum(), kept, 100 * kept / a.sum() if len(a) else np.nan))
    return np.array(rows)


def validate(root, z, level):
    for name, digest in [
        ("sohar", "bfe784101727ab7d641a243b6bf7cbfc92e6d9195b92170b4e649aa1c17c125d"),
        ("dibab", "acc9e050af3d4adbdba1c2a12b4d780b9fc635dae7eb8d8a64060ae67db9f713"),
    ]:
        assert sha256((root / (name + ".tif")).read_bytes()).hexdigest() == digest
    with rasterio.open(root / "dibab.tif") as ds:
        print(
            "sample / field height / fine height / min within 100 m / nearest within 2 m of field height (m)"
        )
        for name, lat, lon in [
            ("DCalc-1", 23.101228, 59.030836),
            ("Dibab-1", 23.101950, 59.029964),
            ("DCALC1_OSL", 23.0989111, 59.0295694),
            ("Base", 23.094091, 59.035736),
            ("FE8", 23.069266, 59.051366),
            ("FE5", 23.068666, 59.052500),
        ]:
            i, j = ds.index(lon, lat)
            a = ds.read(1, window=((i - 25, i + 26), (j - 25, j + 26)))
            x, y = ds.xy(i, j)
            u = np.arange(-25, 26) / 3600
            dist = 111195 * np.hypot(
                (x + u - lon) * np.cos(np.radians(lat)), (y - u[:, None] - lat)
            )
            e = (
                T1[name][2]
                if name in T1
                else {"Base": 70.54, "FE8": 35.50, "FE5": 24.39}[name]
            )
            print(
                name,
                e,
                *(
                    f"{v:.2f}"
                    for v in [
                        a[25, 25],
                        a[dist <= 100].min(),
                        dist[abs(a - e) <= 2].min(),
                    ]
                ),
            )
    g, xy, km, area, slope = region(z, 1, (24.36, 56.74))
    ocean = component(g <= level, (0, -1))
    dist = 12742 * np.arcsin(cKDTree(xy[ocean.ravel()]).query(xy)[0] / 2)
    kept = (
        (km <= 30)
        & (dist <= 10)
        & component(g > level, (-1, 0)).ravel()
        & (g.ravel() > 0)
    )
    i, j = np.where(kept.reshape(g.shape))
    with rasterio.open(root / "sohar.tif") as ds:
        assert j.max() < 192
        a = ds.read(1)
        cells = np.stack(
            [
                a[
                    360 + 15 * r + 1 : 360 + 15 * r + 16,
                    720 + 15 * c : 720 + 15 * c + 15,
                ]
                for r, c in zip(i, j)
            ]
        )
        print(
            "Sohar positive cells / connected / fine samples / positive fine samples",
            len(i),
            int(component(g > 0, (-1, 0))[i, j].sum()),
            cells.size,
            int((cells > 0).sum()),
        )


def report(root):
    z, levels, series = source(root)
    for name, (t, s, e, h, u) in T1.items():
        val = np.interp(t, series[:, 0], series[:, 1])
        print(
            name,
            "published rise rate / interpolated sea rise rate",
            *(f"{x:.3f}" for x in [e - h, (e - h) / t, val, e - val, (e - val) / t]),
        )

    print("sample / field and grid elevations")
    for name, lat, lon in [
        ("DCalc-1", 23.101228, 59.030836),
        ("Dibab-1", 23.101950, 59.029964),
        ("DCALC1_OSL", 23.0989111, 59.0295694),
    ]:
        print(
            name,
            T1[name][2],
            round(float(z[int((30 - lat) * 240), int((lon - 47) * 240)]), 2),
        )
    for label, center in [("Dibab", CENTER), ("Sohar", (24.36, 56.74))]:
        print(label)
        print(
            "q, age, rise, effective h, area/dry/share for 2km, 2km gentle, 10km, 10km gentle"
        )
        for q in [1, 2, 4]:
            grid = region(z, q, center)
            for t in [55]:
                for rise in (
                    scenarios(t)
                    if label == "Dibab" and q == 1
                    else ([0, 27.5, 55] if q == 1 else [0])
                ):
                    h = levels[t][1] + rise
                    result = exposure(grid, h)
                    print(q, t, *(f"{x:.2f}" for x in [rise, h, *result.ravel()]))
        print(
            "min max dry % at 45-70 ka over four sea levels for 2km, 2km gentle, 10km, 10km gentle"
        )
        grid = region(z, 1, center)
        for scenario in [0, 1, 2, 3, 4, 5] if label == "Dibab" else [0]:
            rows = np.array(
                [
                    exposure(grid, h + scenarios(t)[scenario])[:, 2]
                    for t, v in levels.items()
                    for h in v
                ]
            )
            print(
                scenario,
                *(
                    f"{v:.2f}"
                    for v in np.column_stack([rows.min(0), rows.max(0)]).ravel()
                ),
            )
        for radius in [20, 25]:
            print(
                "radius",
                radius,
                *(f"{v:.2f}" for v in exposure(grid, levels[55][1], radius)[:, 2]),
            )
        for delta in [-60, -30, 30, 60]:
            print(
                "change in past threshold m",
                delta,
                *(f"{v:.2f}" for v in exposure(grid, levels[55][1] + delta)[:, 2]),
            )
    a, b = T1["DCalc-2"], T1["DCalc-1"]
    for k in [1, 5]:
        y, o = [np.interp(t, series[:, 0], series[:, k]) for t in (a[0], b[0])]
        print("DCalc older minus younger sea level column", k, "%.2f" % (o - y))
    for k in [3, 7]:
        young, old = [np.linspace(t - s, t + s, 101) for t, s, *_ in (a, b)]
        yl = np.interp(young, series[:, 0], series[:, k + 1]).max()
        ol = np.interp(old, series[:, 0], series[:, k]).min()
        print("opposing envelopes min gap", "%.2f" % (ol - yl))
    validate(root, z, levels[55][1])
    return z, levels[55][1]


def draw(z, h, path):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch

    colors = ["#255273", "#f5c070", "#ece8df", "#13907f", "#db6947"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 5.7), facecolor="white")
    for ax, center, name in zip(axes, [CENTER, (24.36, 56.74)], ["Dibab", "Sohar"]):
        grid = region(z, 1, center)
        g, xy, km, area, slope = grid
        ocean = component(g <= h, (0, -1))
        mainland = component(g > h, (-1, 0))
        dist = 12742 * np.arcsin(cKDTree(xy[ocean.ravel()]).query(xy)[0] / 2)
        band = mainland & (dist.reshape(g.shape) <= 10) & (km.reshape(g.shape) <= 30)
        im = np.select([ocean, band & (g <= 0), band, g <= 0], [0, 4, 3, 1], default=2)
        north = round(center[0] + 0.5, 1)
        west = round(center[1] - 0.5, 1)
        extent = (west, west + 1, north - 1, north)
        ax.imshow(
            im,
            extent=extent,
            cmap=ListedColormap(colors),
            vmin=0,
            vmax=4,
            interpolation="nearest",
            aspect=1.09,
        )
        ax.contour(
            km.reshape(g.shape),
            levels=[30],
            colors=["#333333"],
            linewidths=0.9,
            extent=extent,
            origin="upper",
        )
        ax.set(
            xlim=(center[1] - 0.36, center[1] + 0.36),
            ylim=(center[0] - 0.33, center[0] + 0.33),
        )
        ax.set_title(
            f"{name}    /    {exposure(grid, h)[2, 2]:.1f}% above water today",
            loc="left",
            size=13,
        )
        ax.tick_params(labelsize=8)
        ax.set_xlabel("Longitude °E")
    axes[0].set_ylabel("Latitude °N")
    fig.subplots_adjust(left=0.07, right=0.98, top=0.81, bottom=0.18, wspace=0.19)
    fig.text(
        0.07,
        0.93,
        "Two coasts of Oman at 55,000 years ago",
        fontsize=18,
        weight="bold",
        color="#173951",
    )
    fig.text(
        0.07,
        0.87,
        "Land within 10 km of the modelled sea inside each 30 km circle   /   no vertical land movement",
        fontsize=11,
    )
    fig.legend(
        handles=[
            Patch(color=colors[i], label=n)
            for i, n in [
                (3, "Still dry"),
                (4, "Now submerged"),
                (0, "Ancient sea"),
                (1, "Other exposed shelf"),
                (2, "Other land"),
            ]
        ],
        loc="lower center",
        ncol=5,
        frameon=False,
    )
    fig.savefig(path, dpi=140)


if __name__ == "__main__":
    draw(*report(Path(sys.argv[1])), sys.argv[2])
