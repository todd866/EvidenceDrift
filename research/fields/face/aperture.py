"""Measure both sides of the lower orbital margin and test illustrative geometry."""

from itertools import product

import numpy as np

from archshare import source
from linked import EARLY, LATE, select
from rimdepth import LOWER, SERIES, check_source, extrema, spread
from rims import adjust, center, gap, pairs, predictors


def heights(rows):
    a, b = np.array([[float(r[k]) for k in ("OBH", "WMH")] for r in rows]).T
    return np.column_stack((a, b, a + b, a - b))


def fmt(v):
    return " ".join(f"{z:.4f}" for z in v)


def report(main, test):
    print("orbit cheek sum difference")
    for sex in ("F", "M"):
        train = [r for r in main if r["Sex"] == sex]
        lab = np.array([r["Population"] for r in train])
        y = center(heights(train), lab)
        x = center(predictors(train), lab)
        for k in (0, 1, 3, 4):
            e = adjust(x[:, :k], y, x[:, :k], y)
            a, b = e[:, :2].T
            slope = a @ b / (a @ a)
            print(
                sex,
                k,
                "r slope",
                fmt([np.corrcoef(a, b)[0, 1], slope]),
                "sd",
                fmt(e.std(0)),
            )
    train = [r for r in main if r["Sex"] == "M"]
    for cast in (False, True):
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
        t = heights(rows)
        print("cast", cast, "means", fmt(t[:3].mean(0)), fmt(t[3:].mean(0)))
        d = pairs(t)
        print(
            "pair counts with taller orbit, shorter cheek, both, abs(sum gap)<=1, both and abs(sum gap)<=1"
        )
        both = (d[:, 0] > 0) & (d[:, 1] < 0)
        close = abs(d[:, 2]) <= 1
        print(
            sum(d[:, 0] > 0), sum(d[:, 1] < 0), sum(both), sum(close), sum(both & close)
        )
        print("min max pair gaps", fmt(d.min(0)), fmt(d.max(0)))
        for k in (0, 1, 3, 4):
            z = predictors(rows)
            x = predictors(train)
            y = heights(train)
            e = adjust(x[:, :k], y, z[:, :k], t)
            leave = np.array(
                [
                    np.delete(e[:3], i, 0).mean(0) - np.delete(e[3:], j, 0).mean(0)
                    for i, j in product(range(3), range(4))
                ]
            )
            print(
                k,
                "gap",
                fmt(gap(e)),
                "omit min max",
                fmt(leave.min(0)),
                fmt(leave.max(0)),
            )


def lead(h, r, d, g, eye=12.0):
    # Signed horizontal separation at first contact, rim minus eye.
    dz = r * r - (eye + g - h) ** 2
    return np.where(
        dz >= 0,
        eye - d + np.sqrt(np.maximum(0, dz)) - np.sqrt((eye + r) ** 2 - h * h),
        -np.inf,
    )


def union(h, r, series, extra, up, advance, eye=12.0):
    _, du, _, gu, _ = SERIES[series]
    _, dl, _, gl, _ = LOWER[series]
    return np.maximum(
        lead(h, r, du - advance, gu + up, eye), lead(-h, r, dl, gl + extra - up, eye)
    )


def scan():
    h = np.arange(-1200, 1201) / 100
    print(
        "series radius advance gap-expansion upper-allocation: baseline, edited, gains, losses (of 2401)"
    )
    for i, r in product(range(2), (20, 35, 60)):
        old = union(h, r, i, 0, 0, 0) > 0
        for advance in (0, 1, 2, 4):
            for extra, up in [(0, 0), (3, 0), (3, 1.5), (3, 3)]:
                new = union(h, r, i, extra, up, advance) > 0
                print(
                    i + 1,
                    r,
                    advance,
                    extra,
                    up,
                    sum(old),
                    sum(new),
                    sum(new & ~old),
                    sum(old & ~new),
                )
        for eye in (11, 12, 13):
            for aim in (0, 6, 12):
                g = SERIES[i][3]
                cost = lead(np.array([aim]), r, 0, g, eye) - lead(
                    np.array([aim]), r, 0, g + 3, eye
                )
                print(
                    "compensating projection series radius eye aim mm",
                    i + 1,
                    r,
                    eye,
                    aim,
                    fmt(cost),
                )


def varies(n, dm, ds, gm, gs, r, advance, up, power):
    # Upper point alone. Use the same pairing before and after the edit.
    h = np.arange(-1200, 1201) / 100
    depths = np.array(spread(n, dm, ds, power))[:, None, None]
    gaps = np.array(spread(n, gm, gs, power))[None, :, None]
    before = lead(h, r, depths, gaps) > 0
    after = lead(h, r, depths - advance, gaps + up) > 0
    forward = lead(h, r, depths - advance, gaps) > 0
    assert np.all(after <= forward)
    delta = after.sum(2) - before.sum(2)
    assert np.array_equal(delta, (after & ~before).sum(2) - (before & ~after).sum(2))
    return [
        tuple(map(int, extrema(x)))
        for x in (delta, (before & ~after).sum(2), (forward & ~after).sum(2))
    ]


def sensitivity():
    for n, dm, ds, gm, gs in SERIES:
        h = np.arange(-1200, 1201) / 100
        d = np.array(spread(n, dm, ds, 2))[:, None, None]
        g = np.array(spread(n, gm, gs, 2))[None, :, None]
        delta = (lead(h, 20, d - 1, g + 3) > 0).sum(2) - (lead(h, 20, d, g) > 0).sum(2)
        print(
            "n same-rank reverse-rank mean-all",
            n,
            delta.trace(),
            delta[:, ::-1].trace(),
            fmt([delta.sum() / n]),
        )
    print(
        "upper only n power radius advance up | net, previously first lost, loss vs forward alone, each min max"
    )
    for args, power, r, advance, up in product(
        SERIES, (1, 2), (20, 35, 60), (1, 2, 4), (1.5, 3)
    ):
        print(args[0], power, r, advance, up, *varies(*args, r, advance, up, power))


if __name__ == "__main__":
    report(list(source("Howell", True)), list(source("HowellTest", True)))
    check_source()
    scan()
    sensitivity()
