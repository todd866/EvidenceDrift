"""Reanalyse open archaeological supplements S4 and S5, doi:10.1371/journal.pone.0174051."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from subprocess import check_output
import openpyxl

STAGES = ("MIS5", "MIS4", "MIS3")
BASE = "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0174051.s00{}&type=supplementary"


def book(index, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "3", BASE.format(index)])
    assert sha256(raw).hexdigest() == digest
    return openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True)


def read():
    s = book(5, "f64cb770b929120e6a649920f9a20be2569e3219b2d00ab71a354bbaed797c5c")
    rows = s["Raw Data"].values
    header = next(rows)
    columns = [
        header.index(k)
        for k in (
            "MIS",
            "RawMaterialSimple",
            "Researcher",
            "InferredCobbleType",
            "LithicArtifactClass",
            "CortexArea",
            "CortexChatterMarks",
            "CortexRoundness",
            "Elevation",
        )
    ]
    data = [tuple(row[i] for i in columns) for row in rows if row[columns[0]] in STAGES]
    s.close()
    assert [sum(r[0] == m and r[4] is not None for r in data) for m in STAGES] == [
        3104,
        8860,
        2123,
    ]
    s = book(4, "f9da0be88c219f5ed2de311793abc3b386d34dcb524cc8be19ca0598536bfc6f")
    totals = {(m, k): n for m, k, n, *_ in s["Table A"].values}
    typed = {
        (m, k, t): n
        for k, m, field, t, n, *_ in s["Table D"].values
        if field == "InferredCobbleType"
    }
    s.close()
    for k in ("Silcrete", "Quartzite"):
        for m in STAGES:
            a = [r for r in data if r[:2] == (m, k)]
            assert len(a) == totals[m, k]
            for t in ("Cobble", "Outcrop"):
                assert sum(r[3] == t for r in a) == typed[m, k, t]
    return data


def rate(rows):
    return Q(sum(r[3] == "Cobble" for r in rows), sum(r[3] is not None for r in rows))


def crossover(major, rest):
    # gap at weight w: w * major + (1-w) * rest
    return -rest / (major - rest) if major != rest else None


def matched(rows):
    bins = defaultdict(lambda: [[], []])
    for group, part in enumerate(rows):
        for r in part:
            if r[8] is not None:
                bins[int(r[8])][group].append(r)
    shared = [pair for pair in bins.values() if all(pair)]
    n = sum(min(map(len, p)) for p in shared)
    return n, [
        sum(
            min(map(len, p)) * Q(sum(r[3] is not None for r in p[g]), len(p[g]))
            for p in shared
        )
        / n
        for g in (0, 1)
    ]


def pct(x):
    return round(float(100 * x), 3)


def main():
    data = read()
    key = Counter(r[2] for r in data if r[:2] == ("MIS4", "Silcrete")).most_common()[0][
        0
    ]
    print("S4 totals and source counts match. Table 3 class counts match.")
    for rock in ("Silcrete", "Quartzite"):
        stages = []
        keys = set(r[2] for r in data if r[1] == rock)
        assert len(keys) == 6 and None not in keys
        individual = []
        for m in STAGES:
            a = [r for r in data if r[:2] == (m, rock)]
            assert all(r[3] in ("Cobble", "Outcrop", None) for r in a)
            groups = [[r for r in a if (r[2] == key) == j] for j in (True, False)]
            print(
                rock,
                m,
                "N cobble outcrop chatterRecorded roundnessRecorded | cobble/typed %, cobble/all %",
            )
            for label, rows in zip(("all", "largest", "others"), [a] + groups):
                c = Counter(r[3] for r in rows)
                print(
                    label,
                    len(rows),
                    c["Cobble"],
                    c["Outcrop"],
                    sum(r[6] is not None for r in rows),
                    sum(r[7] is not None for r in rows),
                    pct(rate(rows)),
                    pct(Q(c["Cobble"], len(rows))),
                )
            n, coverage = matched(groups)
            print("shared elevation weight and typed %", n, *map(pct, coverage))
            for label, eligible in [
                ("flakes", lambda r: r[4] == "FlakeFlakeFrag"),
                ("visible", lambda r: r[5] in (1, "Partial")),
            ]:
                print(
                    label,
                    "cobble/typed",
                    *[
                        f"{sum(r[3] == 'Cobble' and eligible(r) for r in g)}/{sum(r[3] is not None and eligible(r) for r in g)}"
                        for g in groups
                    ],
                )
            individual.append({k: rate([r for r in a if r[2] == k]) for k in keys})
            stages.append(list(map(rate, groups)))
        print(
            "equal weight across all six %",
            *[pct(sum(x.values()) / len(keys)) for x in individual],
        )
        print(
            "number increasing across six",
            *[
                sum(y[k] > x[k] for k in keys)
                for x, y in zip(individual, individual[1:])
            ],
        )
        major, rest = [b - a for a, b in zip(stages[1], stages[2])]
        print("MIS3 minus MIS4 pp, largest and others", pct(major), pct(rest))
        root = crossover(major, rest)
        if root is not None and 0 <= root <= 1:
            print("common largest weight at tie", root, pct(root))
        for w in (Q(1, 6), Q(1, 2)):
            print(
                "weight",
                w,
                "standardized %",
                *[pct(w * x + (1 - w) * y) for x, y in stages],
            )


if __name__ == "__main__":
    main()
