"""Aggregate checks for one ancient-panel marker and a facial-ratio study."""

import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path

import openpyxl
from scipy.stats import f, studentized_range

from kidney import SHA


def marker(path):
    assert sha256(Path(path).read_bytes()).hexdigest() == SHA
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    terms = [
        set(r[11].split(";"))
        for r in list(book.worksheets[13].values)[3:18]
        if "neural crest" in r[2]
    ]
    assert len(terms) == 3 and all(t == terms[0] for t in terms)
    hits = [
        r
        for r in list(book.worksheets[10].values)[1:]
        if r[9] in terms[0] and r[13] == "YES"
    ]
    book.close()
    assert len(hits) == 4
    (row,) = [r for r in hits if r[9] == "BMP4"]
    assert row[3:6] == ("A", "A", "G")
    return row[2], row[6:9]


def table(path):
    if (
        sha256(Path(path).read_bytes()).hexdigest()
        != "d5c74fce8724777cadb2047336a6e1a8eaec6b7b7f81d2ea540fa772da618ea2"
    ):
        raise ValueError("Check the version of the facial study XML")
    root = ET.parse(path)
    assert root.findtext(".//article-id") == "10.3389/fdmed.2025.1546295"
    rows = root.findall(".//table-wrap[@id='T3']//tr")
    data = {}
    for row in rows[1:]:
        cells = ["".join(x.itertext()).strip() for x in row]
        if cells[0].startswith("rs"):
            current = {}
            ns = [int(re.search(r"=\s*(\d+)", x)[1]) for x in cells[1:4]]
            data[cells[0]] = (ns, current)
            if cells[0] == "rs17563":
                assert [x[:2] for x in cells[1:4]] == ["AA", "AG", "GG"]
        else:
            assert len(cells) == 8
            current[cells[0]] = cells[1:]
    assert len(data) == 5 and all(len(t) == 10 for n, t in data.values())
    return data


def fit(n, m, s):
    # m,s in natural units. Linear projection onto 0,1,2 copies.
    size = sum(n)
    mean = sum(a * b for a, b in zip(n, m, strict=True)) / size
    xbar = Q(n[1] + 2 * n[2], size)
    xx = sum(a * (i - xbar) ** 2 for i, a in enumerate(n))
    xy = sum(n[i] * (i - xbar) * m[i] for i in range(3))
    between = sum(a * (x - mean) ** 2 for a, x in zip(n, m, strict=True))
    within = sum((a - 1) * x * x for a, x in zip(n, s, strict=True))
    linear = xy**2 / xx
    mse = within / (size - 3)
    return (
        float(xy / xx),
        float(linear / between),
        float(between / (between + within)),
        f.sf(float(between / 2 / mse), 2, size - 3),
        f.sf(float(linear * (size - 2) / (within + between - linear)), 1, size - 2),
        f.sf(float((between - linear) / mse), 1, size - 3),
    )


def hwe(n):
    a, b, _c = n
    p = Q(2 * a + b, 2 * sum(n))
    return float(sum(n) * (1 - b / (2 * sum(n) * p * (1 - p))) ** 2)


def main(book, xml):
    snp, freq = marker(book)
    tab = table(xml)
    print("marker, aSA, KGP, Juhoansi frequencies", snp, *(round(x, 6) for x in freq))
    print("marker, genotyped, HWE chi-square, smallest table p, below .05")
    for name, (sizes, measures) in tab.items():
        p = [float(x[-1]) for x in measures.values()]
        print(name, sum(sizes), f"{hwe(sizes):.5f}", min(p), sum(x < 0.05 for x in p))
    n, traits = tab[snp]
    cells = traits["Ch-Ch:Ls-Li"]
    m, s = zip(*(map(Q, re.findall(r"\d+\.\d+", v)) for v in cells[1::2]), strict=True)
    print("BMP4 n means SD", n, *map(float, m), *map(float, s))
    print("slope fraction-between fraction-total omnibus-p additive-p departure-p")
    point = fit(n, m, s)
    print(*(f"{v:.7f}" for v in point))
    assert round(point[3], 3) == float(cells[-1])
    mse = sum((a - 1) * x * x for a, x in zip(n, s, strict=True)) / (sum(n) - 3)
    q = float(m[2] - m[1]) / float(mse * (Q(1, n[1]) + Q(1, n[2])) / 2) ** 0.5
    print("Tukey GG vs AG", f"{studentized_range.sf(q, 3, sum(n) - 3):.6f}")
    corners = []
    for delta in product([Q(-1, 200), Q(1, 200)], repeat=6):
        x = [v + d for v, d in zip(m + s, delta, strict=True)]
        corners.append(fit(n, x[:3], x[3:]))
    for op in (min, max):
        print(
            op.__name__,
            "over corners",
            *(f"{op(col):.7f}" for col in zip(*corners, strict=True)),
        )
    assert tab["rs1533767"][0][0] == 2
    print("WNT11 AA lip min-max mean(SD)", *tab["rs1533767"][1]["Ch-Ch:Ls-Li"][:2])


if __name__ == "__main__":
    main(*sys.argv[1:])
