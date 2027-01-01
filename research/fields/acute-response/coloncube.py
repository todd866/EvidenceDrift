"""Projection audit. Supply the pinned survival/colon CSV as argument."""

import csv, sys, hashlib, itertools
from pathlib import Path
from math import prod, comb
from fractions import Fraction as F
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

path = Path(sys.argv[1])
assert (
    hashlib.sha256(path.read_bytes()).hexdigest()
    == "6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee"
)
with path.open() as f:
    rows = [r for r in csv.DictReader(f) if r["etype"] == "2" and r["rx"] != "Lev"]
assert len(rows) == len({r["id"] for r in rows}) == 619
print(
    "missing nodes, inconsistent when present",
    sum(not r["nodes"] for r in rows),
    sum(int(r["node4"]) != (int(r["nodes"]) > 4) for r in rows if r["nodes"]),
)
cells = list(itertools.product([0, 1], repeat=3))
parity = np.array([(-1) ** sum(c) for c in cells])


def margins(level):
    return np.array(
        [
            [int(all(c[i] for i in sub)) for c in cells]
            for n in range(level + 1)
            for sub in itertools.combinations(range(3), n)
        ]
    )


def bounds(level, y, n):
    mat = margins(level)
    assert np.linalg.matrix_rank(mat) == [1, 4, 7, 8][level]
    if level == 2:
        assert not (mat @ parity).any()
    out = []
    for e in np.eye(8, dtype=int):
        ends = []
        for s in [1, -1]:
            r = milp(
                s * e,
                integrality=1,
                bounds=Bounds(0, n),
                constraints=LinearConstraint(mat, mat @ y, mat @ y),
            )
            assert r.success
            x = np.rint(r.x).astype(int)
            assert (
                (x >= 0).all() and (x <= n).all() and np.array_equal(mat @ x, mat @ y)
            )
            ends.append(int(e @ x))
        out.append(ends)
    if level == 2:
        possible = [
            y + parity * t
            for t in range(-int(n.max()), int(n.max()) + 1)
            if ((y + parity * t >= 0) & (y + parity * t <= n)).all()
        ]
        assert np.array_equal(
            np.array(out).T, [np.min(possible, axis=0), np.max(possible, axis=0)]
        )
        print("compatible arm tables", len(possible))
    return out


def run(axis, h, impute):
    print(axis, h, impute)
    n = np.zeros((2, 8), int)
    y = np.zeros_like(n)
    unknown = np.zeros_like(y)
    for r in rows:
        a = ["Lev+5FU", "Obs"].index(r["rx"])
        j = cells.index((int(r["age"]) >= 65, int(r["sex"]), int(r[axis])))
        n[a, j] += 1
        if int(r["time"]) <= h and r["status"] == "1":
            y[a, j] += 1
        elif int(r["time"]) < h and r["status"] == "0":
            y[a, j] += impute
            unknown[a, j] += 1
    assert n.sum(1).tolist() == [304, 315] and (n > 0).all()
    print("deaths, unknown", y.sum(1), unknown.sum())
    for level in range(4):
        t, c = [
            np.array(bounds(level, yy - impute * u, nn - u)) + impute * u[:, None]
            for yy, nn, u in zip(y, n, unknown)
        ]
        ranges = [
            (
                F(t[i][0], int(n[0, i])) - F(c[i][1], int(n[1, i])),
                F(t[i][1], int(n[0, i])) - F(c[i][0], int(n[1, i])),
            )
            for i in range(8)
        ]
        amb = [l < 0 < u for l, u in ranges]
        print(
            "order, ambiguous cells, people, weighted mean width pp",
            level,
            sum(amb),
            n[:, amb].sum(),
            round(
                sum(float(u - l) * w for (l, u), w in zip(ranges, n.sum(0)))
                * 100
                / 619,
                2,
            ),
        )
        if level == 2:
            tables = []
            for yy, nn, uu in zip(y, n, unknown):
                candidates = []
                for shift in range(-int(nn.max()), int(nn.max()) + 1):
                    w = yy + parity * shift
                    if (w >= impute * uu).all() and (w <= nn - (1 - impute) * uu).all():
                        for axis0 in range(3):
                            assert np.array_equal(
                                yy.reshape(2, 2, 2).sum(axis0),
                                w.reshape(2, 2, 2).sum(axis0),
                            )
                        candidates.append((shift, w))
                tables.append(candidates)

            def difference(a, b):
                return a * n[1] - b * n[0]

            actual = difference(*y)
            worlds = [
                (i, j, difference(a, b))
                for (i, a), (j, b) in itertools.product(*tables)
            ]

            def mass(u, v):
                return prod(
                    comb(int(nn - uu), int(yy - impute * uu))
                    for nn, uu, yy in zip(
                        n.flat,
                        unknown.flat,
                        (y + np.array([u, v])[:, None] * parity).flat,
                    )
                )

            weights = [mass(u, v) for u, v, r in worlds]
            print(
                "conditional probability-order tail",
                sum(w for w in weights if w <= mass(0, 0)) / sum(weights),
            )
            diff = [
                sum(w for w, (_, _, r) in zip(weights, worlds) if r[i] * actual[i] < 0)
                / sum(weights)
                for i in range(8)
            ]
            print(
                "conditional opposite, expected occupancy",
                np.round(diff, 4),
                np.dot(n.sum(0), diff),
            )
            for limit in (1, 2, 3, 100):
                options = [
                    (i, j, r) for i, j, r in worlds if max(abs(i), abs(j)) <= limit
                ]

                def weight(mask):
                    return int(n[:, mask].sum())

                print(
                    "per-cell limit, max weight opposite observed, max between worlds",
                    limit,
                    max(weight(r * actual < 0) for i, j, r in options),
                    max(
                        weight(r * s < 0) for i, j, r in options for k, l, s in options
                    ),
                )
            for i, (l, u) in enumerate(ranges):
                print(
                    cells[i],
                    n[:, i],
                    y[:, i],
                    t[i],
                    c[i],
                    round(100 * float(l), 2),
                    round(100 * float(u), 2),
                )


for axis in ["node4", "obstruct"]:
    for impute in [0, 1]:
        run(axis, 1095, impute)
