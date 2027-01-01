"""Audit anatomy labels, independent lookups and phased reference correlations."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median
import re
import sys
import openpyxl
import pymupdf
from phasecheck import panels, fetch, chromosome, ld

EYE = "Superomedial orbital region"
VAULT = "Anterior cranial vault"
cols = (1, 7, 13)


def read(root):
    path = root / "media-1.xlsx"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "1927b530102ebae250d188291c86f29bfcd2ca827d1d15f45f3372c6de3c3606"
    )
    w = openpyxl.load_workbook(path, read_only=True)
    a = list(w["Data S1"].values)[3:]
    b = list(w["Data S2"].values)[4:]
    w.close()
    assert len(set(x[2] for x in a)) == len(a) == len(b) == 2579
    assert all(x[2] == y[0] for x, y in zip(a, b))
    assert len(set(x[9] for x in a)) == 1175
    for y in b:
        for j in cols:
            if y[j + 3]:
                assert y[j + 1] > 0.4
            assert y[j + 2] == (y[0] == y[j])
            assert y[j + 3] == (y[j] is not None and y[j] != y[0])
            assert (y[j] is None) == (y[j + 5] is None) == (y[j + 4] is None)
    path = root / "sk2.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "1c8fa6cf2166d9d2294307055cf82bee09b7fb603cdac35129a4c4e6d88347f9"
    )
    with pymupdf.open(path) as doc:
        text = " ".join(" ".join(doc[i].get_text().split()) for i in [12, 13])
    assert "build 37" in text
    density = [
        (int(chrom), int(pos), rs)
        for chrom, pos, name, rs in re.findall(
            r"\b(\d+) (\d{5,9}) (\d+[pq]\S+ .{1,62}?) *(rs\d+)", text
        )
    ]
    assert len(density) == len(set(x[2] for x in density)) == 78
    return a, b, density


def anatomy(x):
    return {x[11]} | (set(x[12].split(", ")) - {"None"})


def passed(y, exact, offset=5):
    return all(
        y[j + offset] is not None and y[j + offset] < 0.05 and (not exact or y[j + 2])
        for j in cols
    )


def summary(a, b):
    groups = list(map(anatomy, a))
    assert len(set.union(*groups)) == 16
    for j in cols:
        usable = [y for y in b if y[j] is not None]
        print(
            "tested, nominal, BH",
            len(usable),
            *[sum(y[j + i] < 0.05 for y in usable) for i in (4, 5)],
        )
    for exact, offset in [(False, 4), (False, 5), (True, 5)]:
        usable = [
            i
            for i, y in enumerate(b)
            if all(y[j + 2] or (not exact and y[j + 3]) for j in cols)
        ]
        hits = [i for i in usable if passed(b[i], exact, offset)]
        print("direct only, column, usable", exact, offset, len(usable))
        for name, ids in [("tested", usable), ("passed", hits)]:
            both = [i for i in ids if {EYE, VAULT} <= groups[i]]
            print(
                name,
                "markers, loci, eye, vault, both, both loci, all labels",
                len(ids),
                len(set(a[i][9] for i in ids)),
                sum(EYE in groups[i] for i in ids),
                sum(VAULT in groups[i] for i in ids),
                len(both),
                len(set(a[i][9] for i in both)),
                sum(len(groups[i]) == 16 for i in ids),
            )
        print(
            "passed by primary label", sorted(Counter(a[i][11] for i in hits).items())
        )
        print(
            "primary eye and vault tested",
            *[sum(a[i][11] == region for i in usable) for region in [EYE, VAULT]],
        )
        expected = 0
        for k in sorted(set(len(groups[i]) for i in hits)):
            pool = [i for i in usable if len(groups[i]) == k]
            target = set(pool) & set(hits)
            shared = {i for i in pool if {EYE, VAULT} <= groups[i]}
            expected += len(target) * len(shared) / len(pool)
        print("expected both matching label count", round(expected, 3))
        if offset == 5 and not exact:
            for i in hits:
                if a[i][11] in (EYE, VAULT):
                    print(
                        "primary",
                        a[i][2],
                        a[i][11],
                        len(groups[i]),
                        *[f"{b[i][j + 5]:.6g}" for j in cols],
                    )


def compare(a, b, density):
    pairs = []
    for x, y in zip(a, b):
        if passed(y, False):
            for c, p, rs in density:
                if c == x[0] and abs(p - x[1]) <= 50000:
                    pairs.append((x, y, p, rs))
    labels = {
        k: p.decode()
        for k, p, *_ in [
            s.split()
            for s in fetch(
                "integrated_call_samples_v3.20130502.ALL.panel"
            ).splitlines()[1:]
        ]
    }
    assert set(labels.values()) == panels
    for x, y, p, rs in pairs:
        marker = x[2]
        print(
            "pair",
            marker,
            rs,
            abs(p - x[1]),
            passed(y, True),
            {EYE, VAULT} <= anatomy(x),
            flush=True,
        )
        calls = chromosome(str(x[0]), [(x[1], marker), (p, rs)], labels)
        if marker not in calls:
            assert marker == "rs776700095" and rs in calls
            print("unresolved by exact ID and coordinate")
            continue
        assert set(calls) == {marker, rs}
        values = [ld(calls[marker][k], calls[rs][k]) for k in sorted(panels)]
        v = [t for t in values if t is not None]
        print(
            "panels, min median max, >=.9",
            len(v),
            *[round(t, 5) for t in (min(v), median(v), max(v))],
            sum(t >= 0.9 for t in v),
        )


if __name__ == "__main__":
    a, b, d = read(Path(sys.argv[1]))
    summary(a, b)
    compare(a, b, d)
