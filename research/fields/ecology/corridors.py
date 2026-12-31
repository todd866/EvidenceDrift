"""Fixed meeting places and moving shores on a static relief grid."""

import sys
from itertools import groupby
from pathlib import Path

import numpy as np

from shelfarea import field, grid, levels, ocean


def stable(z, high, distance_low, radius):
    return (z > high) & (distance_low <= radius)


def runs(mask, w, step):
    good = (mask & (w > 0)).any(0)[(w > 0).any(0)]
    longest = max((len(list(g)) for v, g in groupby(good) if not v), default=0)
    return 100 * good.mean(), longest * step * np.cos(np.deg2rad(35))


def report(root, factor):
    z, w, step = grid(root, factor)
    today = ocean(z, 0)
    lev = levels(root)
    series = [lev[a] for a in range(95, 106)]
    cases = [(min(q), max(q)) for q in zip(*series)] + [
        (min(map(min, series)), max(map(max, series))),
        (lev[100][0], lev[100][0]),
    ]
    print(
        "arcsec",
        15 * factor,
        "low high km | area, % drowned, % longitudes, max gap km, % longitudes still dry, max dry gap km",
    )
    for low, high in cases:
        d = field(z, low, today, step)[2]
        for r in (1, 2, 5, 10):
            keep = stable(z, high, d, r)
            a = w[keep].sum()
            print(
                low,
                high,
                r,
                *(
                    f"{v:.2f}"
                    for v in (
                        a,
                        100 * w[keep & today].sum() / a,
                        *runs(keep, w, step),
                        *runs(keep & ~today, w, step),
                    )
                ),
            )
    radii = (1, 2, 5, 10)
    counts = np.zeros((4, *z.shape), np.uint8)
    for q in series:
        land, _, d = field(z, q[0], today, step)
        for k, r in enumerate(radii):
            counts[k] += land & (d <= r)
    d = field(z, cases[0][0], today, step)[2]
    print(
        "radius, index weight, eligible km2 or km2-snapshots, % drowned, % meeting rule all eleven dates among all / dry / submerged, dry enrichment"
    )
    for r, c in zip(radii, counts):
        assert np.array_equal(c == 11, stable(z, cases[0][1], d, r))
        for visits in (False, True):
            a = w * (c if visits else c > 0)
            p = [
                a[(c == 11) & k].sum() / a[k].sum()
                for k in (np.ones_like(today), ~today, today)
            ]
            print(
                r,
                "visits" if visits else "places",
                *(
                    f"{v:.3f}"
                    for v in (
                        a.sum(),
                        100 * a[today].sum() / a.sum(),
                        *(100 * q for q in p),
                        p[1] / p[0],
                    )
                ),
            )
    print(
        "central, east edge of 1-degree bin, % of first km ever retained today, % stable among all eligible and among dry eligible"
    )
    for i in range(6):
        mask = (np.arange(z.shape[1]) - 120 // factor) // (240 // factor) == i
        eligible = w * mask * (counts[0] > 0)
        fixed = w * mask * (counts[0] == 11)
        print(
            21 + i,
            *(
                f"{v * 100:.2f}"
                for v in (
                    eligible[~today].sum() / eligible.sum(),
                    fixed.sum() / eligible.sum(),
                    fixed[~today].sum() / eligible[~today].sum(),
                )
            ),
        )

    print(
        "first km, sea-level column, dates, area ever eligible, stable % all, stable % dry, relative deposition required for dry majority vs all majority"
    )
    for col in (0, 1, 2):
        c = counts[0].copy()
        if col:
            c.fill(0)
            for q in series:
                land, _, d = field(z, q[col], today, step)
                c += land & (d <= 1)
        a = w[c > 0].sum()
        s = w[c == 11].sum()
        ad = w[(c > 0) & ~today].sum()
        sd = w[(c == 11) & ~today].sum()
        print(
            col,
            11,
            *(
                f"{v:.3f}"
                for v in (a, 100 * s / a, 100 * sd / ad, (ad - sd) / sd, (a - s) / s)
            ),
        )
        print(
            "eleven to one, all and dry %",
            *(f"{1100 * x / (y + 10 * x):.2f}" for x, y in [(s, a), (sd, ad)]),
        )
    print("central, omitted bin west edge, % stable all and dry")
    for i in range(6):
        mask = (np.arange(z.shape[1]) - 120 // factor) // (240 // factor) != i
        areas = w * mask * (counts[0] > 0)
        fixed = w * mask * (counts[0] == 11)
        print(
            20 + i,
            *(
                f"{v:.2f}"
                for v in (
                    100 * fixed.sum() / areas.sum(),
                    100 * fixed[~today].sum() / areas[~today].sum(),
                )
            ),
        )


if __name__ == "__main__":
    for f in (1, 2):
        report(Path(sys.argv[1]), f)
