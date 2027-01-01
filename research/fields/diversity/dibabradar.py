"""Co-registered radar rate comparison, Pavlopoulos et al. Mendeley Data v1."""

import sys, zipfile, hashlib
from pathlib import Path
import numpy as np
from rasterio.io import MemoryFile
from rasterio.warp import transform

FILES = {
    "d": "f9d7f1cc35a3d9d7da207339499444515b7e3193e9d05981d3e8f0d48a07824e",
    "q": "1bae78ce538f3e0e6847d538c3ff7d1d689553de3af8928dfb2a1be5d6b0c414",
    "daq": "ecadd60721086364b68f5248384edf5379f5b2b77f5a713b9ad2f24fe0256ae5",
}
# Table 1, rows 4, 2/3, 17 and 14. Geographic centres only.
CENTRES = {
    "Dag8g": (23.160333, 58.993278),
    "DCalc": (23.101228, 59.030836),
    "FE13": (22.921050, 59.209633),
    "FE7": (22.843050, 59.243867),
}


def member(z, suffix, digest):
    (n,) = [n for n in z.namelist() if n.endswith(suffix)]
    data = z.read(n)
    assert hashlib.sha256(data).hexdigest() == digest
    return data


def layers(root):
    out = []
    with zipfile.ZipFile(root / "dibab.zip") as z:
        member(
            z,
            "InSar info.txt",
            "47ce4ef16c88fbba8908c0492db4338435b6712124421ea800b08c0729818b7e",
        )
        for k, digest in FILES.items():
            w = member(
                z,
                "_" + k + ".tfw",
                "6ad0f015b6be483aa2874f037ae35815da475ca61009545c18bcc1501dc0b187",
            )
            dx, b, c, dy, x, y = np.fromstring(w.replace(b",", b"."), sep=" ")
            assert (dx, b, c, dy) == (30, 0, 0, -30)
            with MemoryFile(member(z, "_" + k + ".tif", digest)) as f, f.open() as ds:
                assert ds.crs.to_epsg() == 32640 and ds.shape == (5569, 5890)
                assert ds.xy(0, 0) == (x, y) and ds.xy(1, 1) == (x + dx, y + dy)
                assert ds.scales == (1.0,) and ds.offsets == (0.0,) and ds.nodata == 0
                a = ds.read(1)
                assert np.isfinite(a).all()
                out.append(a)
    return out, x, y


def common(arr, x, y):
    i, j = np.where((arr[0] != 0) & (arr[1] != 0) & (arr[2] != 0))
    return np.column_stack([x + 30 * j, y - 30 * i]), np.column_stack(
        [a[i, j] for a in arr]
    ).astype(float)


def residuals(data):
    d, q, r = data.T
    return np.column_stack([d, q, r, d - q, r - (d - q)])


def shift_check(arr):
    # All nine comparisons on the same interior and complete 3x3 neighbourhood.
    from scipy.ndimage import binary_erosion

    d, q, r = arr
    i, j = np.where(binary_erosion((d != 0) & (q != 0) & (r != 0), np.ones((3, 3))))
    print(
        "interior n, RMSE after optimal offset shifting residual, by row then column -1 0 1"
    )
    print(len(i))
    for row in [-1, 0, 1]:
        print(
            *(
                f"{np.std(r[i + row, j + col].astype(float) - d[i, j] + q[i, j]):.4f}"
                for col in [-1, 0, 1]
            )
        )


def report(root):
    arr, x, y = layers(root)
    xy, data = common(arr, x, y)
    print(
        "valid cells initial, quadratic, residual, intersection",
        *[np.count_nonzero(a) for a in arr],
        len(data),
    )
    v = residuals(data)
    err = v[:, -1]
    print("residual minus direct subtraction, mean SD and 5/25/50/75/95 percentiles")
    print(
        *(
            f"{x:.5f}"
            for x in [err.mean(), err.std(), *np.percentile(err, [5, 25, 50, 75, 95])]
        )
    )
    print(
        "absolute mismatch >0.1, >1, >0.5 after mean correction, >0.5 after 2.3 correction"
    )
    print(
        (abs(err) > 0.1).sum(),
        (abs(err) > 1).sum(),
        (abs(err - err.mean()) > 0.5).sum(),
        (abs(err - 2.3) > 0.5).sum(),
    )
    shift_check(arr)
    lat, lon = zip(*CENTRES.values())
    pts = np.array(transform("EPSG:4326", "EPSG:32640", lon, lat)).T
    dist = [np.hypot(*(xy - p).T) for p in pts]
    print(
        "radius m, location, n, mean initial, quadratic, archived residual, direct residual, difference"
    )
    for radius in [500, 1000, 2000, 3000]:
        rows = []
        for name, t in zip(CENTRES, dist):
            sub = v[t <= radius]
            rows.append(sub.mean(axis=0))
            print(radius, name, len(sub), *(f"{x:.4f}" for x in rows[-1]))
        diff = np.mean(rows[:2], axis=0) - np.mean(rows[2:], axis=0)
        print("NW minus SE", *(f"{x:.4f}" for x in diff))
    return xy, v, pts


def diagnostic(xy, v):
    x, y = ((xy - xy.mean(0)) / xy.std(0)).T
    X = np.column_stack([np.ones(len(x)), x, y, x * y, x * x, y * y])
    z = np.column_stack([v[:, 1], v[:, 0] - v[:, 2], v[:, -1]])
    c = np.linalg.lstsq(X, z, rcond=None)[0]
    print("quadratic fit RMSE for q, d-daq, mismatch")
    print(*(f"{t:.5f}" for t in (z - X @ c).std(0)))
    for size in [300, 1200, 4800]:
        a, b = (xy // size).astype(int).T
        _, ids = np.unique(a * (b.max() + 1) + b, return_inverse=True)
        e = v[:, -1]
        local = np.bincount(ids, e) / np.bincount(ids)
        print(
            "block m, occupied blocks, RMSE after separate offsets",
            size,
            len(local),
            f"{(e - local[ids]).std():.5f}",
        )


def plot(xy, v, pts, path):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
    means = np.array([v[np.hypot(*(xy - p).T) <= 2000].mean(0) for p in pts])
    for i, label, color in [
        (2, "Archived residual", "#046968"),
        (3, "Initial minus trend", "#b84c29"),
    ]:
        a.bar(
            np.arange(4) + (i - 2.5) * 0.37, means[:, i], 0.37, label=label, color=color
        )
    a.set_xticks(range(4), CENTRES.keys())
    a.axhline(0, color="#334455", lw=0.8)
    a.set(
        ylabel="Line-of-sight rate (mm/year)",
        xlabel="Northwest                                  Southeast",
        ylim=(-4, 4),
    )
    a.set_title("Mean within 2 km of each site", loc="left")
    a.legend(frameon=False, fontsize=9, loc="lower left")
    e = v[:, -1]
    n, edges = np.histogram(e, bins=np.arange(-1, 4.01, 0.1))
    b.stairs(100 * n / len(e), edges, fill=True, color="#86babc")
    b.axvline(e.mean(), color="#11364f", label="Best constant (1.71)")
    b.axvline(2.3, color="#b84c29", ls="--", label="2.30 for scale")
    b.set(
        xlabel="Archived minus calculated (mm/year)",
        ylabel="Share of all shared cells (%)",
    )
    b.set_title("Difference across the full map", loc="left")
    b.legend(frameon=False, fontsize=9, loc="upper left")
    for ax in (a, b):
        ax.spines[["right", "top"]].set_visible(False)
    fig.savefig(path, dpi=150)


if __name__ == "__main__":
    xy, v, pts = report(Path(sys.argv[1]))
    diagnostic(xy, v)
    plot(xy, v, pts, sys.argv[2])
