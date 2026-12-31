"""What changes if only societies with a separate facility enter a comparison?"""

import sys
from fractions import Fraction as Q
from pathlib import Path

import pandas as pd

from locations import locations


def prepare(root):
    t, d = locations(root)
    fields = ["B032", "B036"]
    t = t.join(
        d[d.Var_ID.isin(fields)].pivot(
            index="Soc_ID", columns="Var_ID", values="Code_ID"
        )
    )
    assert set(t.B036) == {f"B036-{i}" for i in range(1, 8)}
    assert set(t.B032) == {f"B032-{i}" for i in range(1, 6)} | {"B032-NA"}
    t["building"] = ~t.B036.isin(["B036-1", "B036-2"])
    t["relief"] = t.B032.isin(["B032-4", "B032-5"])
    t["roles"] = t.B034 != "Absent"
    t["aq"] = t.B004 == "Fishing (aquatic)"
    t["settled"] = t.B009 == "Sedentary"
    return t


def cells(g, flag="relief", visible="building"):
    if flag == "relief":
        g = g[g.B032 != "B032-NA"]
    a, b = g[g[visible]], g[~g[visible]]
    return tuple(map(int, (a[flag].sum(), len(a), b[flag].sum(), len(b))))


def rate(row, q):
    hits, n, other, m = row
    return (hits + q * other) / (n + q * m)


def polynomial(a, b):
    # Numerator of near minus far under relative inclusion weight q.
    h, n, g, m = a
    j, r, k, s = b
    return h * r - j * n, h * s + g * r - j * m - k * n, g * s - k * m


def summary(label, t, km=25, flag="relief", visible="building"):
    rows = [cells(t[mask], flag, visible) for mask in (t.km <= km, t.km > km)]
    print(
        label,
        km,
        flag,
        visible,
        *rows,
        "gap points at q=0,.25,.5,.75,1",
        *(
            f"{float(100 * (rate(rows[0], q) - rate(rows[1], q))):.2f}"
            if all(r[1] + q * r[3] for r in rows)
            else "NA"
            for q in (Q(x, 4) for x in range(5))
        ),
        "coeff",
        *polynomial(*rows),
    )


def report(root):
    t = prepare(root)
    t["host_too"] = t.B036 != "B036-1"
    t["no_sweat_only"] = t.building & (t.B036 != "B036-3")
    print("counts group, near, total, B036 codes 1..7, B032 codes 1..5 and missing")
    for (s, a, n), g in t.groupby(["settled", "aq", t.km <= 25]):
        print(
            s,
            a,
            n,
            len(g),
            *(int((g.B036 == f"B036-{i}").sum()) for i in range(1, 8)),
            *(int((g.B032 == f"B032-{i}").sum()) for i in (1, 2, 3, 4, 5, "NA")),
        )
    print("near then far: hits-visible n-visible hits-other n-other")
    u = t[t.settled & t.aq]
    for label, g in [
        ("all", t),
        ("mobile-aquatic", t[~t.settled & t.aq]),
        ("settled-aquatic", u),
    ]:
        summary(label, g)
        summary(label, g, flag="roles")
    print("settled aquatic distance band, relief cells, role cells, host count")
    for band, g in u.groupby(
        pd.cut(u.km, [-1, 25, 50, 100, float("inf")]), observed=True
    ):
        print(band, cells(g), cells(g, "roles"), (g.B036 == "B036-2").sum())
    for km in (10, 50, 100):
        summary("settled-aquatic", u, km)
    for v in ("host_too", "no_sweat_only"):
        summary("settled-aquatic", u, visible=v)
    for region in sorted(set(u.region)):
        summary("omit-" + region, u[u.region != region])
    matched = []
    for region, g in u.groupby("region"):
        if (g.km <= 25).nunique() == 2:
            summary("only-" + region, g)
            matched.append(g)
    summary("matched-regions", pd.concat(matched))
    summary("normal", u[u.B005 == "Normal"])
    summary("buffer25to100", u[(u.km <= 25) | (u.km > 100)])


if __name__ == "__main__":
    report(Path(sys.argv[1]))
