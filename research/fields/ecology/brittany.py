"""Recount published summaries only. No raw genomes."""

from pathlib import Path
from statistics import mean
from hashlib import sha256
from itertools import product
from collections import defaultdict
import sys
import openpyxl
import pymupdf


def check(path, digest):
    assert sha256(path.read_bytes()).hexdigest() == digest
    return path


def read_data(root):
    sheet = openpyxl.load_workbook(
        check(
            root / "01.xlsx",
            "7817783c3905345ff4c09749698cd89a0932633a07cfaac9d31b763d48fb1902",
        ),
        data_only=True,
    ).active
    rows = []
    for i in range(7, 29):
        r = [c.value for c in sheet[i]]
        if not isinstance(r[18], float | int):
            continue
        if i == 21:
            assert (
                r[10].startswith("R_Combine")
                and sheet["B19"].value == sheet["B20"].value
            )
            r[:5] = [c.value for c in sheet[19]][:5]
        rows.append(
            (
                r[0][0],
                r[1][0],
                round(r[18] * 100),
                r[20],
                r[21],
                r[4] != "not analysed",
                r[3] == "Adult",
                str(r[14]).endswith("AMS") or i == 21,
                r[19],
            )
        )
    with pymupdf.open(
        check(
            root / "si.pdf",
            "e22cc1d02591b6c10c8fa2a7e933f6a4687323bc672d7679e8a5b378808d5843",
        )
    ) as pdf:
        lines = pdf[43].get_text().split()
    fits = []
    for j, key in enumerate(lines):
        if key.startswith(("tev", "hoe")) and len(key) == 6:
            a, b, c, se, p = map(float, lines[j + 1 : j + 6])
            assert abs(a + b + c - 1) < 1e-7
            fits.append((c, p, lines[j + 7]))
    assert len(rows) == 18 and len(fits) == 9
    return rows, fits


def graves(rows):
    g = defaultdict(list)
    for r in rows:
        g[r[:2]].append(r[2])
    return {k: mean(v) / 100 for k, v in g.items()}


def compare(rows):
    g = graves(rows)
    h, t = ([v for (s, _), v in g.items() if s == site] for site in "HT")
    gaps = [a - b for a, b in product(h, t)]
    return (
        len(h),
        len(t),
        mean(gaps),
        min(gaps),
        max(gaps),
        sum(x > 0 for x in gaps),
        len(gaps),
    )


def overlap(a, b):
    return min(a[3], b[3]) >= max(a[4], b[4])


def main(root):
    rows, fits = read_data(root)
    print(
        "Boncuklu negative / infeasible / p<.05 / total",
        sum(c < 0 for c, p, f in fits),
        sum(f == "FALSE" for c, p, f in fits),
        sum(p < 0.05 for c, p, f in fits),
        len(fits),
    )
    for site in "HT":
        x = [r[2] for r in rows if r[0] == site]
        print(site, len(x), f"row mean {mean(x) / 100:.3f}")
    print("grave counts H T | mean min max gap (points) | positive total")
    for name, subset in [
        ("all", rows),
        ("adult", [r for r in rows if r[6]]),
        ("no AMS tag", [r for r in rows if not r[7]]),
        ("genomic", [r for r in rows if r[5]]),
        ("without J", [r for r in rows if r[:2] != ("H", "J")]),
    ]:
        a, b, c, d, e, f, g = compare(subset)
        print(name, a, b, f"{c:.3f} {d:.3f} {e:.3f}", f, g)
    pairs = [
        (a, b)
        for a, b in product(rows, repeat=2)
        if a[0] == "H" and b[0] == "T" and overlap(a, b)
    ]
    print(
        "overlapping row intervals: positive total",
        sum(a[2] > b[2] for a, b in pairs),
        len(pairs),
    )
    g = graves(rows)
    print("C minus J", f"{g['H', 'C'] - g['H', 'J']:.3f}")
    print(
        "grave means x600 H T",
        *[sum(round(v * 600) for (s, _), v in g.items() if s == site) for site in "HT"],
    )
    print(
        "largest grave mean x600 H, smallest T",
        max(round(v * 600) for (s, _), v in g.items() if s == "H"),
        min(round(v * 600) for (s, _), v in g.items() if s == "T"),
    )

    weights = []
    for r in rows:
        n = sum(t[:2] == r[:2] for t in rows)
        weights.append(r[8] / (n * (8 if r[0] == "H" else -5)))
    independent = sum(w * w for w in weights) ** 0.5
    shared = abs(sum(weights))
    by_site = (
        sum(sum(w for w, r in zip(weights, rows) if r[0] == s) ** 2 for s in "HT")
        ** 0.5
    )
    print(
        "gap SD independent / shared / site shared",
        f"{independent:.3f} {shared:.3f} {by_site:.3f}",
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
