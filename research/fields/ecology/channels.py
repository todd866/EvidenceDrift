"""Reanalyse published f4 summaries in Nakatsuka et al. (2020), Data 3B, C, H and I."""

from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import median
import sys
import openpyxl

SHA = "c19129b7d3de3a0dbaf75bebe15da3ad409250ba934c46037163ff17b17a9492"
GROUPS = ("Yamana", "Kawéskar", "Selknam", "Aónikenk", "Haush")
CANOE = set(GROUPS[:2])


def group(label):
    return label.split("_")[0]


def gap(values, chosen):
    return min(v for g, v in values if g in chosen) - max(
        v for g, v in values if g not in chosen
    )


def compare(records, chosen=CANOE):
    a = [v for g, v, z in records if g in chosen]
    b = [v for g, v, z in records if g not in chosen]
    wins = sum(x > y for x in a for y in b)
    return len(a), len(b), wins, len(a) * len(b), min(a) - max(b)


def report(path):
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("unexpected supplement")
    book = openpyxl.load_workbook(path, data_only=True, read_only=True)
    b, c = book.worksheets[1:3]
    assert b.title.startswith("B.f4") and c.title.startswith("C. f4")
    data = list(b.values)[2:]
    print("B: positive toward first reference; f4 in millionths")
    seen = None
    for first, second in [
        ("PuntaSantaAna", "LaArcillosa2"),
        ("Ayayema", "PuntaSantaAna"),
        ("Ayayema", "LaArcillosa2"),
    ]:
        rows = [
            r
            for r in data
            if r[1] and group(r[1]) in GROUPS and first in r[2] and second in r[3]
        ]
        ids = {r[1] for r in rows}
        assert len(rows) == len(ids) == 17 and (seen is None or ids == seen)
        seen = ids
        assert all(r[0] == "Mbuti.DG" and r[4] * r[5] > 0 for r in rows)
        records = [(group(r[1]), round(-1e6 * r[4]), -r[5]) for r in rows]
        print(first, second)
        print("n1 n2 wins pairs gap", *compare(records))
        print("mixed with canoe", *compare(records, CANOE | {"Haush"}))
        print(
            "exclude mission and expedition",
            *compare(
                [
                    v
                    for v, r in zip(records, rows)
                    if not any(k in r[1] for k in ("Mission", "Expedition"))
                ]
            ),
        )
        for side in [True, False]:
            zs = [z for g, v, z in records if (g in CANOE) == side]
            print(
                "canoe" if side else "other",
                "Z min max above3 absAbove3",
                min(zs),
                max(zs),
                sum(z > 3 for z in zs),
                sum(abs(z) > 3 for z in zs),
            )
        values = [(g, median([v for h, v, z in records if h == g])) for g in GROUPS]
        gaps = [gap(values, set(pair)) for pair in combinations(GROUPS, 2)]
        print(
            "median gap, splits at least as large, total",
            gaps[0],
            sum(d >= gaps[0] for d in gaps),
            len(gaps),
        )
    print("C: direct cross-category contrasts, positive toward canoe")
    for first in ["PuntaSantaAna", "LaArcillosa2", "Ayayema"]:
        zs = []
        for r in list(c.values)[2:]:
            if not r[1] or first not in r[1]:
                continue
            assert r[0] == "Mbuti.DG" and {group(r[2]), group(r[3])} <= set(GROUPS)
            left, right = group(r[2]) in CANOE, group(r[3]) in CANOE
            if left != right:
                zs.append(-r[5] if left else r[5])
        print(
            first, len(zs), sum(z > 0 for z in zs), sum(z > 3 for z in zs), sorted(zs)
        )
    h, i = book.worksheets[7:9]
    assert h.title.startswith("H.f4") and i.title.startswith("I. f3")
    local = [
        -r[5]
        for r in list(h.values)[2:]
        if r[2]
        and "PuntaSantaMaria" in r[2]
        and "Yekchal" in r[3]
        and group(r[1]) in set(GROUPS) - CANOE
    ]
    print(
        "H: outside canoe labels toward Punta Santa Maria",
        len(local),
        min(local),
        max(local),
    )
    print("I: Haush target, first and second proxies, f3, SE, Z")
    for r in list(i.values)[2:]:
        if r[2] and group(r[2]) == "Haush":
            print(group(r[0]), group(r[1]), *r[3:6])
    book.close()


if __name__ == "__main__":
    report(Path(sys.argv[1]))
