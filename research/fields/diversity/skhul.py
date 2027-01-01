"""Skhul shell length ranks and the cost of requiring a coastal stop."""

import hashlib
import sys
from math import comb
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf
import rasterio
from scipy import ndimage
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from qafclock import CS, GROUP, HASH, TILE, TL, extract

PDF = "74d33fb186c8e707ae586f1b568d996b05cecf28e9e44dc6c31edc395cf82ca7"
# Figure 3 native image. First x tick, bin indices with visible bars,
# pixel width per bin, baseline, upper tick, upper count, printed N.
PANELS = [
    (24, range(2, 14), 15.75, 237, 26.5, 70, 341),
    (24, range(3, 14), 15.75, 465.5, 255, 70, 312),
    (319, range(2, 10), 14.3, 236, 25.5, 100, 329),
    (319, range(3, 10), 14.3, 465, 254.5, 100, 312),
]


def heights(a, params, width=4, threshold=205):
    x, bins, step, bot, top, limit, _ = params
    out = []
    for i in bins:
        mid = round(x + step * (i + 0.5))
        s = a[:, mid - width : mid + width + 1].mean(1)
        k = (
            np.flatnonzero(s[int(top) + 2 : int(bot) - 1] < threshold)[-1]
            + int(top)
            + 2
        )
        y = np.arange(k - 1, k + 1)
        out.append((bot - np.average(y, weights=255 - s[y])) * limit / (bot - top))
    return np.array(out)


def tail(n, loss):
    # Pick two ranks among n + 2. Loss counts cross-pairs won by modern shells.
    i, j = np.triu_indices(n + 2, 1)
    return np.count_nonzero(2 * n + 1 - i - j <= loss) / comb(n + 2, 2)


def bounds(counts, first, missing, shift):
    # Both ancient shell lengths fall in identified 0.5 mm bins.
    bins = np.arange(first, first + len(counts)) + shift
    lo = sum(counts[bins > k].sum() for k in (12, 13))
    hi = sum(counts[bins >= k].sum() for k in (12, 13)) + 2 * missing
    n = int(counts.sum() + missing)
    return lo, hi, tail(n, lo), tail(n, hi)


def read(root):
    for n, h in {**HASH, "sk79.pdf": PDF}.items():
        if hashlib.sha256((root / n).read_bytes()).hexdigest() != h:
            raise ValueError(n)
    with pymupdf.open(root / "sk79.pdf") as doc:
        pix = pymupdf.Pixmap(doc, doc[3].get_images()[1][0])
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape((513, 526))
    for label, par in zip("ABCD", PANELS):
        v = heights(a, par)
        counts = np.rint(v).astype(int)
        missing = par[-1] - counts.sum()
        totals = [
            np.rint(heights(a, par, w, t)).sum()
            for w in (3, 4, 5)
            for t in (185, 205, 225)
        ]
        print(
            label,
            counts.tolist(),
            "read",
            counts.sum(),
            "printed",
            par[-1],
            "range",
            int(min(totals)),
            int(max(totals)),
        )
        if label in "AB":
            for extra in sorted({0, missing}):
                for shift in (0, 1, 2):
                    l, h, p, q = bounds(counts, par[1].start, extra, shift)
                    print(
                        f"add {extra} unknown, shift {shift / 2} mm: losses {l}-{h}, rank tail {p:.6f}-{q:.6f}"
                    )
    d = extract(root / "qfig78.jpg")
    print("Qafzeh XXI plotted centres inside conditional Skhul interval [100,135] ka")
    for k, g in [
        ("TL", TL == 21),
        ("EU", GROUP == 369),
        ("LU", GROUP == 369),
        ("CS", CS == 369),
    ]:
        v = d[k][g]
        print(k, len(v), sum((v >= 100) & (v <= 135)), np.round(v, 1).tolist())


# Window 32-34 N, 34-36 E, 15 arc second cells
def cell(y, x):
    return int((34 - y) * 240), int((x - 34) * 240)


def graph(z, h):
    idx = np.arange(z.size).reshape(z.shape)
    dry = z > h
    water, _ = ndimage.label(~dry, np.ones((3, 3)))
    assert water[240, 0]
    edge = dry & ndimage.binary_dilation(water == water[240, 0])
    links = []
    for i, j in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        a, b = np.where(dry)
        ok = (a + i < z.shape[0]) & (b + j >= 0) & (b + j < z.shape[1])
        a, b = a[ok], b[ok]
        ok = dry[a + i, b + j]
        if i and j:
            ok &= dry[a, b + j] & dry[a + i, b]
        a, b = a[ok], b[ok]
        length = (
            6371
            * np.pi
            / 180
            / 240
            * np.hypot(i, j * np.cos(np.radians(34 - (a + 0.5 + i / 2) / 240)))
        )
        climb = np.abs(z[a + i, b + j] - z[a, b]) / 1000
        links.append(np.stack([idx[a, b], idx[a + i, b + j], length, climb]))
    f, t, w, c = np.hstack(links)
    return f.astype(int), t.astype(int), w, c, idx[edge]


def routes(z, h, penalties, points, diagnose=True):
    f, t, w, c, edge = graph(z, h)
    start = np.array([np.ravel_multi_index(cell(*p), z.shape) for p in points])
    assert np.all(z.ravel()[start] > h)
    for k in penalties:
        mat = csr_matrix((w + k * c, (f, t)), shape=(z.size, z.size))
        costs = dijkstra(mat, indices=start, directed=False)
        q = costs[0, edge]
        lat = 34 - (edge // z.shape[1] + 0.5) / 240
        lon = 34 + (edge % z.shape[1] + 0.5) / 240
        west = (abs(lat - 32.67) <= 0.05) & (lon < 34.99)
        b = costs[1, edge]
        if diagnose and h in (-60, -46, -37, -17, 0, 3, 6, 9, 15) and k == 0:
            print(
                "target",
                h,
                "endpoints Q, S",
                *[
                    round(float(x), 2)
                    for x in (
                        lat[q.argmin()],
                        lon[q.argmin()],
                        lat[b.argmin()],
                        lon[b.argmin()],
                    )
                ],
                "extra any / local",
                *[
                    round(float(costs[1, start[0]] + b[m].min() - q[m].min()), 1)
                    for m in (np.ones(len(edge), bool), west)
                ],
            )

        assert np.isfinite(q.min())
        if len(points) > 2:
            inland = dijkstra(mat, indices=edge, directed=False, min_only=True)
            lat = 34 - (np.arange(z.size) // z.shape[1] + 0.5) / 240
            detour = inland + costs[0] - q.min()
            for width in (0.15, 0.30, 0.45):
                belt = (
                    (abs(lat - 32.67) <= width)
                    & (abs(inland - inland[start[1]]) <= 0.5)
                    & np.isfinite(costs[0])
                )
                print(
                    "belt",
                    h,
                    k,
                    width,
                    int(belt.sum()),
                    *[
                        round(float(np.mean(detour[belt] <= detour[start[1]] + tol)), 3)
                        for tol in (0.000001, 1)
                    ],
                )
        for i, s in enumerate(costs[1:], 1):
            b = s[edge]
            via = s[start[0]] + b.min()
            assert np.isfinite(via) and via >= q.min() - 1e-6
            yield (
                k,
                i,
                np.array(
                    [
                        q.min(),
                        b.min(),
                        s[start[0]],
                        via,
                        via - q.min(),
                        (q + b).min() - q.min() - b.min(),
                        s[start[0]] + b[west].min() - q[west].min(),
                    ]
                ),
            )


def plot(levels, data, out):
    t = np.array([v[0] for v in levels])
    fig, (ax, bx) = plt.subplots(
        2, 1, figsize=(8, 5.6), sharex=True, height_ratios=[1.6, 1]
    )
    ax.plot(t, data[:, 0], color="#35756e", label="Qafzeh to nearest shore", lw=2.2)
    ax.plot(t, data[:, 3], color="#913d25", label="With a stop at Skhul", lw=2.2)
    ax.fill_between(t, data[:, 0], data[:, 3], color="#f4ddba")
    ax.plot(t, data[:, 1], color="#5d5a77", label="Skhul to nearest shore", lw=2)
    ax.set(ylabel="One-way distance (km)", ylim=(0, 53))
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper center")
    ax.set_title(
        "The cost of a coastal stop changed with the shoreline",
        weight="bold",
        loc="left",
        pad=10,
    )
    bx.plot(t, data[:, 4], label="Stop at Skhul", color="#913d25", lw=2)
    bx.plot(t, data[:, 5], label="Agree on one beach", color="#35756e", ls="--", lw=2)
    bx.plot(
        t, data[:, 6], label="Stop, western shore only", color="#674986", ls=":", lw=2.3
    )
    bx.legend(frameon=False, ncol=3, loc="upper left", fontsize=8)
    bx.set(
        xlabel="Thousands of years ago",
        ylabel="Extra distance (km)",
        ylim=(-0.4, 11.4),
        xlim=(100, 135),
    )
    for a in ax, bx:
        a.spines[["top", "right"]].set_visible(False)
        a.grid(axis="y", alpha=0.15)
    fig.tight_layout()
    fig.savefig(out, dpi=150)


def main(root):
    read(root)
    with rasterio.open(root / TILE) as ds:
        z = ds.read(1)[2640:3120, 960:1440]
    levels = [
        (int(r.split()[0]), round(float(r.split()[1])))
        for r in (root / "spratt2016.txt").read_text().splitlines()
        if r.split() and r.split()[0].isdigit() and 100 <= int(r.split()[0]) <= 135
    ]
    points = [(32.68, 35.30), (32.67, 34.97), (32.67, 34.965), (32.67, 34.975)]
    print(
        "sea m | penalty | position | Q-shore S-shore Q-S via extra common-shore excess local-only detour"
    )
    results = {}
    for h in sorted({h for t, h in levels} | {-60, -37, -17, 0, 6, 9, 15}):
        full = h in (0, 3, -46)
        for k, i, v in routes(
            z, h, [0, 5, 10] if full else [0], points if full else points[:2]
        ):
            results[h, k, i] = v
            if full:
                print(h, k, i, *np.round(v, 1))
    data = np.array([results[h, 0, 1] for _, h in levels])
    plot(levels, data, sys.argv[2])
    print(
        "100-135 ka, 1 ka steps, min/max",
        np.round(data.min(0), 1),
        np.round(data.max(0), 1),
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
