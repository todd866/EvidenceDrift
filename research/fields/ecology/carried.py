"""What can shell sorting tell us about shared practices?"""

import hashlib
import io
import sys
from collections import Counter
from itertools import product
from math import comb, prod
from pathlib import Path
from xml.etree import ElementTree as ET

import openpyxl

import mnasra


def read(path):
    root = Path(path)
    a = mnasra.read(root / "s7")
    raw = (root / "s8").read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest()
        == "cede048d9ebd0f2de4978dfecbe8d7a4ca6da62f032e2aaca6888be0cb544bf6"
    )
    b = list(openpyxl.load_workbook(io.BytesIO(raw), data_only=True).active.values)[1:]
    xml = (root / "beads.xml").read_bytes()
    assert (
        hashlib.sha256(xml).hexdigest()
        == "f7dfecc0beb2837f3ace13dd3ad12ff05845311a5ca038f76e6b1f30df3ed28d"
    )
    table = list(ET.fromstring(xml).iter("table-wrap"))[3]
    rows = [["".join(c.itertext()).strip() for c in r] for r in table.iter("tr")]
    counts = {}
    for row in rows[1::2]:
        cells = {
            k: int(v or "0") for k, v in zip(rows[0][2:-1], row[2:-1], strict=True)
        }
        assert sum(cells.values()) == int(row[-1])
        counts[row[0]] = tuple(cells[k] for k in "adg")
    assert len(b) == 44
    return a, counts, tuple(Counter(z[13] for z in b)[k] for k in "adg")


def margins(c, n, t, b):
    # x = inland archaeological counts. Fix all two-way margins.
    per_category = [tuple(z) for z in zip(c, n, t, b, strict=True)]
    ranges = [
        range(max(0, k - j), min(k + i, k + l) + 1) for i, j, k, l in per_category
    ]
    weights = {}
    for x in product(*ranges):
        if sum(x) != sum(t):
            continue
        weights[x] = prod(
            comb(i + j, i + k - v) * comb(k + l, v)
            for (i, j, k, l), v in zip(per_category, x, strict=True)
        )
    return weights


def tail(weights, t):
    return sum(v for v in weights.values() if v <= weights[t]) / sum(weights.values())


def evaluate(c, n, t, b):
    print("joint", len(margins(c, n, t, b)), f"{tail(margins(c, n, t, b), t):.6g}")
    for i, j in [(1, 2), (1, 0), (2, 0)]:
        r, s, u, v = [(z[i], z[j]) for z in (c, n, t, b)]
        raw = u[0] * r[1] / (u[1] * r[0])
        net = raw * s[0] * v[1] / (s[1] * v[0])
        print(
            "adg"[i] + "/" + "adg"[j],
            f"{raw:.3f} {net:.3f} {tail(margins(r, s, u, v), u):.6g}",
        )


def raw_weights(c, t):
    pairs = list(zip(c, t, strict=True))
    return {
        x: prod(comb(i + j, v) for (i, j), v in zip(pairs, x, strict=True))
        for x in product(*(range(min(i + j, sum(t)) + 1) for i, j in pairs))
        if sum(x) == sum(t)
    }


def report(path):
    a, table, beach = read(path)
    c, t, b, n = table.values()
    assert (c, t, b, n, beach) == (
        (61, 49, 107),
        (3, 18, 6),
        (160, 10, 13),
        (12, 1, 2),
        (12, 1, 3),
    )
    assert c == tuple(Counter(z[21] for z in a)[k] for k in "adg")
    print("unperforated, central, large")
    for key, z in table.items():
        print(key, *z)
    print("S2", *beach)
    print("equal supply proportions: probability-ordered tails")
    for i in [(0, 1, 2), (1, 2), (1, 0), (2, 0)]:
        r, u = [tuple(z[j] for j in i) for z in (c, t)]
        print("".join("adg"[j] for j in i), f"{tail(raw_weights(r, u), u):.6g}")
    print("comparison, raw ratio, relative enrichment, conditional tail")
    for label, ref in [("table", n), ("inventory", beach)]:
        print(label)
        evaluate(c, ref, t, b)
        # Assign up to five broken inland fragments to the three categories.
        results = []
        for x in product(range(6), repeat=3):
            if sum(x) > 5:
                continue
            u = tuple(i + j for i, j in zip(t, x, strict=True))
            results.append(
                (
                    tail(margins(c, ref, u, b), u),
                    u[1] * c[2] * ref[1] * b[2] / (u[2] * c[1] * ref[2] * b[1]),
                )
            )
        print(
            "broken scenarios",
            len(results),
            "ranges: joint tail, adjusted central/large",
        )
        for vals in zip(*results, strict=True):
            print(f"{min(vals):.6g} {max(vals):.6g}")
    print(
        "common sorting fitted inland, widening alone at coast: r, initial central, conversions, conversions among shape-a at minimum"
    )
    for r in (n[2], beach[2]):
        multiplier = t[1] * b[2] / (t[2] * b[1])
        initial = (c[1] + c[2]) * multiplier / (multiplier + r)
        change = initial - c[1]
        damaged = sum(z[21] == "g" and z[15] != "a" for z in a)
        print(r, f"{initial:.2f} {change:.2f} {change - damaged:.2f}")
    print("coastal class, n, facet, lip facet, pigment, both facet and pigment")
    for k in "dg":
        g = [z for z in a if z[21] == k]
        print(
            k,
            len(g),
            *(sum(bool(z[j]) for z in g) for j in [23, 24, 31]),
            sum(bool(z[23] and z[31]) for z in g),
        )
    print("coastal screens central large central share")
    for name, f in [
        ("all", lambda z: True),
        ("8b", lambda z: z[7] == "US-8b"),
        ("shape-a", lambda z: z[15] == "a"),
        ("facet", lambda z: z[23]),
        ("pigment", lambda z: z[31]),
        ("either", lambda z: z[23] or z[31]),
        ("both", lambda z: z[23] and z[31]),
    ]:
        h = Counter(z[21] for z in a if f(z))
        print(name, h["d"], h["g"], f"{h['d'] / (h['d'] + h['g']):.3f}")


if __name__ == "__main__":
    report(sys.argv[1])
