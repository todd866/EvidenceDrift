"""Aggregate comparisons across and within series. Source files stay in memory."""

from itertools import product

import numpy as np

from archshare import source
from linked import EARLY, LATE, select

KEYS = ["SOS", "GLS", "WMH", "MLS", "XML", "ZYB", "JUB"]


def read(rows):
    x = np.array([[float(r[k]) for k in KEYS] for r in rows])
    assert np.isfinite(x).all() and (x[:, 2:] > 0).all()
    return np.column_stack((x, 100 * x[:, 3] / x[:, 4]))


def predictors(rows):
    x = np.array(
        [
            [float(r[k]) for k in ("NOL", "XCB", "BBH", "ZYB", "NPH", "OBB", "OBH")]
            for r in rows
        ]
    )
    return np.column_stack((np.cbrt(x[:, :3].prod(axis=1)), x[:, 3:]))


def adjust(x, y, z, t):
    X = np.column_stack((np.ones(len(x)), x))
    b, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
    assert rank == X.shape[1]
    return t - np.column_stack((np.ones(len(z)), z)) @ b


def center(y, labels):
    out = y.copy()
    for group in sorted(set(labels)):
        k = labels == group
        out[k] -= y[k].mean(axis=0)
    return out


def show(x, k=0):
    return " ".join(
        "NA" if i == 5 and k >= 3 else f"{0 if abs(z) < 0.00005 else z:.4f}"
        for i, z in enumerate(x)
    )


def gap(y):
    return y[:3].mean(axis=0) - y[3:].mean(axis=0)


def pairs(y):
    return (y[:3, None, :] - y[None, 3:, :]).reshape(12, -1)


def fossils(train, test, cast):
    select(test, cast)
    rows = [
        next(
            r
            for r in test
            if r["Tribe"] == name
            and (name != "Skhul V" or cast == ("CAST" in r["Origin"]))
        )
        for name in EARLY + LATE
    ]
    assert all(r["Sex"] == "M" for r in rows)
    t = read(rows)
    print("Skhul cast", cast)
    print("earlier", show(t[:3].mean(0)))
    print("later", show(t[3:].mean(0)))
    d = pairs(t)
    print("early larger", *(d > 0).sum(axis=0))
    print("equal", *(d == 0).sum(axis=0))
    print("larger arch and smaller", *((d[:, :1] > 0) & (d < 0)).sum(axis=0))
    print(
        "larger arch and both lower cheek measures smaller",
        int(((d[:, 0] > 0) & (d[:, 2] < 0) & (d[:, 3] < 0)).sum()),
    )
    # Exact worst-case ratio bounds from independent half-mm rounding
    # of each archived length and subtense. Not a restoration error model.
    lo = 100 * (t[:, 3] - 0.5) / (t[:, 4] + 0.5)
    hi = 100 * (t[:, 3] + 0.5) / (t[:, 4] - 0.5)
    print(
        "half-mm ratio gap extremes",
        show([lo[:3].mean() - hi[3:].mean(), hi[:3].mean() - lo[3:].mean()]),
    )
    y = read(train)
    x, z = predictors(train), predictors(rows)
    for k in (0, 1, 3, 5):
        e = adjust(x[:, :k], y, z[:, :k], t)
        leave = np.array(
            [
                np.delete(e[:3], i, 0).mean(0) - np.delete(e[3:], j, 0).mean(0)
                for i, j in product(range(3), range(4))
            ]
        )
        print(k, "gap", show(gap(e), k))
        print(k, "drop min", show(leave.min(0), k))
        print(k, "drop max", show(leave.max(0), k))
        if k:
            outside = ((z[:, :k] < x[:, :k].min(0)) | (z[:, :k] > x[:, :k].max(0))).any(
                axis=1
            )
            print(k, "beyond any training range", outside.sum())


def compare(train):
    y = read(train)
    x = predictors(train)
    labels = np.array([r["Population"] for r in train])
    print("reference", train[0]["Sex"], len(y), len(set(labels)))
    print("raw arch r", show(np.corrcoef(y.T)[0]))
    for k in (0, 1, 3, 5):
        v = center(y, labels)
        w = center(x, labels)[:, :k]
        e = adjust(w, v, w, v)
        print(k, "within arch r", show(np.corrcoef(e.T)[0], k))
    for col in (2, 3):
        part = []
        for g in sorted(set(labels)):
            a = y[labels == g]
            if len(a) > 1 and a[:, 0].std() > 0 and a[:, col].std() > 0:
                part.append(np.corrcoef(a[:, 0], a[:, col])[0, 1])
        print(
            KEYS[col],
            "series positive,negative,total,median r",
            sum(v > 0 for v in part),
            sum(v < 0 for v in part),
            len(part),
            f"{np.median(part):.4f}",
        )
    counts = np.zeros((3, 3), int)
    for group in sorted(set(labels)):
        a = y[labels == group]
        i, j = np.where(a[:, None, 0] - a[None, :, 0] >= 2)
        for h, col in enumerate((2, 3, 7)):
            delta = a[i, col] - a[j, col]
            counts[h] += [sum(delta < 0), sum(delta == 0), sum(delta > 0)]
    print(
        "arch at least 2 mm larger, WMH MLS ratio smaller/equal/larger",
        *counts.flatten(),
    )


if __name__ == "__main__":
    main = list(source("Howell", True))
    test = list(source("HowellTest", True))
    print(*KEYS, "100MLS/XML")
    for sex in ("F", "M"):
        train = [r for r in main if r["Sex"] == sex]
        compare(train)
    for cast in (False, True):
        fossils(train, test, cast)
