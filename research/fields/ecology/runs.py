"""Noncommercial aggregate analysis of Jorgensen 1980. WNAI v3.2, CC BY-NC 4.0.
See RUNS.md. No source rows are written.
"""

from collections import defaultdict, Counter
from itertools import product
from fractions import Fraction
from feuds import read, NORTH, CAL

INLAND = list(range(93, 114))
KEYS = (135, 136, 146, 245, 259, 260, 312, 318, 335, 339, 340, 436)


def records():
    rows = defaultdict(dict)
    for row in read(
        "data", "701282700c3d57131c6c01a0f3112c7fb76e05b77596d801614ec5b6ac773316"
    ):
        k = int(row["Var_ID"][4:])
        if k not in KEYS:
            continue
        r = rows[int(row["Soc_ID"][4:])]
        assert k not in r
        code = row["Code_ID"].split("-")[-1]
        r[k] = None if code == "NA" else int(code)
    for row in read(
        "societies", "d505868abdd837d171aae8e5f454dc2cb4d49b07a654e851fcda317c92a90641"
    ):
        i = int(row["ID"][4:])
        assert set(rows[i]) == set(KEYS)
        rows[i]["lang"] = row["Glottocode"] or str(i)
    assert len(rows) == 172
    return rows


def select(rows, strict=False):
    return [
        r
        for r in rows
        if r[135] == 7 and r[146] == 3 and (not strict or (r[136] == 5 and r[245] == 4))
    ]


def counts(group):
    assert all(all(r[k] is not None for k in (312, 318, 335, 259, 260)) for r in group)
    assert all((r[312] == 1) == (r[318] == 1) for r in group)
    return (
        len(group),
        sum(r[318] == 3 for r in group),
        sum(r[312] != 1 for r in group),
        sum(r[335] == 3 for r in group),
        sum(r[335] == 3 and r[318] == 3 for r in group),
        sum(r[335] == 3 and r[340] == 1 for r in group),
        sum(r[335] == 3 and r[340] is None for r in group),
        sum(r[339] == 2 for r in group),
        sum(r[339] is None for r in group),
        sum(r[260] > 1 for r in group),
        sum(r[259] > 1 for r in group),
    )


def contrast(a, b):
    # Northwest minus inland rates in the two dimensions.
    n, r, _, c, *_ = counts(a)
    m, s, _, d, *_ = counts(b)
    return Fraction(r, n) - Fraction(s, m), Fraction(c, n) - Fraction(d, m)


def crossing(rank, office):
    return -office / (rank - office)


def completions(a, b):
    optional = [[r for r in g if r[136] == 5 and r[245] is None] for g in (a, b)]
    left, right = optional
    for flags in product((False, True), repeat=len(left) + len(right)):
        yield contrast(
            select(a, True) + [r for r, f in zip(left, flags) if f],
            select(b, True) + [r for r, f in zip(right, flags[len(left) :]) if f],
        )


def main():
    data = records()
    print("full survey 259", sorted(Counter(r[259] for r in data.values()).items()))
    for strict in (False, True):
        print(
            "strict",
            strict,
            "n rank descent office both office_access1 office_accessNA scarcity2 scarcityNA visiting redistribution",
        )
        groups = []
        for name, ids in zip(
            ("Northwest", "Inland", "California"), (NORTH, INLAND, CAL)
        ):
            allrows = [data[i] for i in ids]
            group = select(allrows, strict)
            groups.append(group)
            print(name, *counts(group))
            assert all(r[436] in (1, 2, 3) for r in group)
            print(
                "slavery codes 2-3, also office, also office and no rank",
                sum(r[436] > 1 for r in group),
                sum(r[436] > 1 and r[335] == 3 for r in group),
                sum(r[436] > 1 and r[335] == 3 and r[318] != 3 for r in group),
            )
            print("leadership", sorted(Counter(r[335] for r in group).items()))
            print("access allocation", Counter(r[340] for r in group).most_common())
            if not strict:
                print(
                    "high production without trapped weir",
                    sum(r[135] == 7 and r[146] != 3 for r in allrows),
                    "dominant fish missing team",
                    sum(r[136] == 5 and r[245] is None for r in group),
                )
        a, b = groups[:2]
        if not strict:
            possible = list(completions(a, b))
            print(
                "crew completions",
                len(possible),
                "ranges",
                *((str(min(xs)), str(max(xs))) for xs in zip(*possible)),
            )
        diff = contrast(a, b)
        print("rate differences and rank weight at equality", *diff, crossing(*diff))
        langs = {r["lang"] for r in a + b}
        scores = [
            contrast(*[[r for r in g if r["lang"] != lang] for g in (a, b)])
            for lang in langs
        ]
        print(
            "delete one language",
            len(langs),
            "ranges",
            *((str(min(xs)), str(max(xs))) for xs in zip(*scores)),
            "weight range",
            min(crossing(*x) for x in scores),
            max(crossing(*x) for x in scores),
        )


if __name__ == "__main__":
    main()
