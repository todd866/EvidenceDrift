"""Spatial sensitivity of shell wear and pigment at El Mnasra."""

import hashlib
import io
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, dist
from pathlib import Path

import openpyxl


def read(path):
    raw = Path(path).read_bytes()
    if (
        hashlib.sha256(raw).hexdigest()
        != "f0d70ae9e2614233bb44fb9383daec16522349e9fd03573044b951a2e0269766"
    ):
        raise ValueError("Check S1 workbook version")
    sheet = openpyxl.load_workbook(io.BytesIO(raw), data_only=True).active
    head, *rows = list(sheet.values)
    assert (
        len(rows) == 284
        and head[23] == "Usewear/Facet"
        and head[31] == "Presence of pigment"
    )
    a = [z for z in rows if z[8] == "Tritia gibbosula"]
    assert len(a) == 272 and all((z[23] == "Y") == any(z[24:30]) for z in a)
    assert Counter(z[16] for z in a) == {"Shiny": 90, "Matte": 101, "Chalky": 81}
    return a


def counts(a):
    return (
        len(a),
        sum(z[23] == "Y" for z in a),
        sum(z[31] == "Y" for z in a),
        sum(z[23] == "Y" and z[31] == "Y" for z in a),
    )


def exact(groups):
    # Permute pigment labels within each stratum with both margins fixed.
    ways = {0: 1}
    expected = Fraction()
    observed = 0
    for n, w, p, b in groups:
        observed += b
        expected += Fraction(w * p, n)
        nxt = defaultdict(int)
        for s, k in ways.items():
            for j in range(max(0, p + w - n), min(w, p) + 1):
                nxt[s + j] += k * comb(w, j) * comb(n - w, p - j)
        ways = nxt
    return float(expected), sum(v for k, v in ways.items() if k >= observed) / sum(
        ways.values()
    )


def calc(a, keys):
    groups = defaultdict(list)
    for z in a:
        groups[tuple(z[i] for i in keys)].append(z)
    return exact([counts(g) for g in groups.values()])


def packing(points, diameter):
    # All subsets whose members cannot share a patch of this diameter.
    sets = [()]
    for i, p in enumerate(points):
        sets.extend(
            [g + (i,) for g in sets if all(dist(points[j], p) > diameter for j in g)]
        )
    return max(sets, key=len)


def partition(points, diameter):
    # Within each part every pair is at most diameter apart.
    from functools import cache

    @cache
    def best(rest):
        if not rest:
            return ()
        i, *tail = rest
        possible = [(i,)]
        for j in tail:
            possible.extend(
                [
                    g + (j,)
                    for g in possible
                    if all(dist(points[j], points[k]) <= diameter for k in g)
                ]
            )
        return min(
            ((g,) + best(tuple(j for j in tail if j not in g)) for g in possible),
            key=len,
        )

    return best(tuple(range(len(points))))


def report(a):
    print(
        "N wear pigment both | expected and upper tail by pooled, surface, square, square x surface"
    )

    def line(name, data):
        print(
            name,
            *counts(data),
            *(
                f"{e:.2f}/{p:.5f}"
                for e, p in [calc(data, k) for k in ((), (16,), (2,), (2, 16))]
            ),
        )

    line("all", a)
    print("using location fields for pigment")
    line("any-location", [(*z[:31], "Y" if any(z[32:]) else None, *z[32:]) for z in a])
    for name in ("Shiny", "Matte", "Chalky"):
        line(name, [z for z in a if z[16] == name])
    for name in ("8a", "8b", "8c-d"):
        line(
            name,
            [
                z
                for z in a
                if z[7]
                in (["US-8c-d", "US-8c-8d"] if name == "8c-d" else ["US-" + name])
            ],
        )
    placed = [z for z in a if z[6] == "US8"]
    assert all(z[3] and z[4] and z[5] for z in placed)
    line("located", placed)
    for s in ("G11", "G10"):
        line(s, [z for z in placed if z[2] == s])
        line("omit-" + s, [z for z in placed if z[2] != s])
    line("omit-both", [z for z in placed if z[2] not in ("G11", "G10")])
    print(
        "distinct squares with both marks on a shell",
        len({z[2] for z in placed if z[23] and z[31]}),
    )
    both = [z for z in placed if z[23] and z[31]]
    print(
        "diameter cm, separated, minimum parts, separated allowing 5 cm movement per shell, horizontal separated"
    )
    points = [z[3:6] for z in both]
    for cm in [10, 20, 40, 100, 200]:
        d = cm / 100
        print(
            cm,
            len(packing(points, d)),
            len(partition(points, d)),
            len(packing(points, d + 0.1)),
            len(packing([p[:2] for p in points], d)),
        )
    print("8b located both, separated at 40 cm and 1 m")
    b = [z[3:6] for z in both if z[7] == "US-8b"]
    print(len(b), len(packing(b, 0.4)), len(packing(b, 1)))
    print(
        "largest separation m", f"{max(dist(x, y) for x in points for y in points):.3f}"
    )
    print("drop any one located square: pooled then matched tail ranges")
    for keys in [(), (2, 16)]:
        ps = [
            calc([z for z in placed if z[2] != s], keys)[1]
            for s in sorted({z[2] for z in placed})
        ]
        print(f"{min(ps):.5f} {max(ps):.5f}")


if __name__ == "__main__":
    report(read(sys.argv[1]))
