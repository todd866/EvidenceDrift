"""Aggregate reanalysis of Faulkner et al. (2021), CC BY. See PANGA.md."""

import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from subprocess import check_output
import openpyxl

BASE = "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0256761"
BLOCK = (1, 3, 4, 5, 6, 7, 8)


def get(end, digest):
    raw = check_output(
        ["curl", "-fsSL", "--retry", "2", "--max-time", "120", BASE + end]
    )
    assert sha256(raw).hexdigest() == digest
    return raw


def table(node):
    rows = [
        ["".join(cell.itertext()).strip() for cell in row]
        for row in node.findall(".//tr")
    ]
    layers = list(map(int, rows[1][3:-1]))
    counts = Counter()
    family = None
    for row in rows[2:-3]:
        family = row[1] or family
        v = [int(x or 0) for x in row[3:-1]]
        assert sum(v) == int(row[-1] or 0)
        for k, n in zip(layers, v, strict=True):
            counts[k, family] += n
            counts[k, "all"] += n
    assert [counts[k, "all"] for k in layers] == list(map(int, rows[-3][3:-1]))
    return counts, dict(zip(layers, map(Fraction, rows[-1][3:-1]), strict=True))


def work(rows):
    assert (
        rows[0][3:4] == ("Ostreidae",)
        and rows[0][7] == "Conidae"
        and rows[0][27] == "NISP"
    )
    out = {}
    for row in rows[1:]:
        t, c, k = row[:3]
        if t is None:
            continue
        assert (t, c) not in out
        assert sum(n or 0 for n in row[3:26]) == row[27]
        out[t, c] = (k, row[7] or 0, row[3] or 0, row[27])
    return out


def pair(data, trenches, j=1, layers=(9, 10)):
    return tuple(
        sum(r[j] for (t, c), r in data.items() if t in trenches and r[0] == k)
        for k in layers
    )


def choices(data, j, layers):
    counts = Counter()
    for sub in combinations(BLOCK, 3):
        a, b = pair(data, sub, j, layers)
        counts[
            "neither"
            if a == b == 0
            else "tie"
            if a == b
            else "first"
            if a > b
            else "second"
        ] += 1
    return sorted(counts.items())


def run():
    x = ET.fromstring(
        get(
            "&type=manuscript",
            "57f3fc1c9448555c44c1cd11683b7b5b2f415c0ead69ea770650ea121b4de1f7",
        )
    )
    (n, vol), (m, vol2) = map(table, x.findall(".//table-wrap")[:2])
    assert vol == vol2
    raw = get(
        ".s005&type=supplementary",
        "37937cc3a036856496e9e0a9b18180fd6e63a70d86f1ae1b610b59b8dbe328be",
    )
    d = work(list(openpyxl.load_workbook(BytesIO(raw), data_only=True).active.values))
    all_t = {t for t, c in d}
    assert all_t == set(BLOCK) | {2}
    assert all(r[0] in (1, 2, 3) for (t, c), r in d.items() if t == 2)
    print(
        "contexts",
        len(d),
        "Table 1 / S1",
        sum(n[k, "all"] for k in vol),
        sum(r[3] for r in d.values()),
    )
    print("layer volume cones NISP MNI oysters NISP MNI")
    for k in vol:
        assert n[k, "all"] >= pair(d, all_t, 3, (k,))[0]
        for j, f in enumerate(("Conidae", "Ostreidae"), 1):
            assert n[k, f] == pair(d, all_t, j, (k,))[0]
        print(
            k,
            float(vol[k]),
            n[k, "Conidae"],
            m[k, "Conidae"],
            n[k, "Ostreidae"],
            m[k, "Ostreidae"],
        )
    for j, layers in [(1, (9, 10)), (2, (4, 5))]:
        print("layers", layers, "trench counts, positive contexts")
        for t in BLOCK:
            print(
                t,
                pair(d, [t], j, layers),
                tuple(
                    sum(r[0] == k and r[j] > 0 for (tr, c), r in d.items() if tr == t)
                    for k in layers
                ),
            )
        for sub in [(1, 3, 4), (5, 6, 7, 8), BLOCK]:
            print(sub, pair(d, sub, j, layers))
        print("all triples", choices(d, j, layers))
        for k in layers:
            v = [r[j] for r in d.values() if r[0] == k and r[j]]
            print(
                k,
                "density",
                round(float(sum(v) / vol[k]), 3),
                "without largest context",
                sum(v) - max(v),
            )
        common = sorted(
            set.intersection(
                *[{t for (t, c), r in d.items() if r[0] == k} for k in layers]
            )
        )
        a, b = pair(d, common, j, layers)
        print(
            "common S1 trenches",
            common,
            a,
            b,
            "equal density volume ratio first/second",
            Fraction(a, b),
        )
        print(
            "one-trench omissions first minus second",
            [a - b for t in BLOCK for a, b in [pair(d, set(BLOCK) - {t}, j, layers)]],
        )


if __name__ == "__main__":
    run()
