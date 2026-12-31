"""Aggregate Arica trauma summaries. No identifiers in output."""

import hashlib
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from typing import NamedTuple

import openpyxl
from scipy.stats import fisher_exact


class Row(NamedTuple):
    site: str
    period: int
    sex: str
    age: float
    kind: str
    cranial: bool
    healed: bool
    acute: bool
    positive: bool


def read(path):
    raw = Path(path).read_bytes()
    if (
        hashlib.sha256(raw).hexdigest()
        != "718ed41a78a29e9e05d30990b40cc80397647df1165f8bb4ce0f1e288f627e83"
    ):
        raise ValueError("Check workbook digest")
    data = []
    for r in list(openpyxl.load_workbook(path, data_only=True).active.values)[2:]:
        if not r[8]:
            continue
        site, _, age, sex, kind, positive, where, severity, period = r[:9]
        cranial = "Cranial" in (where or "")
        assert not cranial or kind != "Postcranial"
        assert (positive == "Positive") == bool(where) == bool(severity)
        data.append(
            Row(
                site,
                ["Archaic", "Formative", "LIP"].index(period.rstrip("*")),
                sex,
                sum(map(int, age.split("-"))) / 2,
                kind,
                cranial,
                cranial and severity == "Healed",
                bool(severity and severity != "Healed"),
                bool(where),
            )
        )
    assert Counter(z.period for z in data) == {0: 136, 1: 82, 2: 70}
    return data


def sample(data, p, sex=None):
    return [z for z in data if z.period == p and (not sex or z.sex == sex)]


def visible(data):
    return [z for z in data if z.kind != "Postcranial"]


def rate(a, field):
    return F(sum(getattr(z, field) for z in a), len(a))


def standard(a, b, threshold=32.5):
    def split(z):
        return (z.sex, z.kind, z.age >= threshold)

    groups = {split(z) for z in a + b}
    cells = [
        ([z for z in a if split(z) == k], [z for z in b if split(z) == k])
        for k in groups
    ]
    assert all(x and y for x, y in cells)
    return [
        sum(rate(pair[i], "healed") * sum(map(len, pair)) for pair in cells)
        / (len(a) + len(b))
        for i in [0, 1]
    ]


def locality(data):
    print(
        "late Playa Miller-3 records",
        sum(z.site == "Playa Miller-3" for z in sample(data, 2)),
    )
    print(
        "distinct site labels shared early and late",
        len({z.site for z in sample(data, 0)} & {z.site for z in sample(data, 2)}),
    )
    from scipy.stats import binomtest

    print(
        "period, area, skulls, strict, any cranial, 95% illustrative exact binomial limits on strict"
    )
    for p in range(3):
        v = visible(sample(data, p))
        for pm in (True, False):
            g = [z for z in v if z.site.startswith("Playa Miller") == pm]
            if not g:
                continue
            n = len(g)
            k = sum(z.healed for z in g)
            ci = binomtest(k, n).proportion_ci()
            print(
                p,
                "PM" if pm else "other",
                n,
                k,
                sum(z.cranial for z in g),
                f"{ci.low:.4f} {ci.high:.4f}",
            )
    print(
        "comparison: early minus late, early minus early PM, early PM minus late, fraction in first step, missing late other break-even"
    )
    for sex in [None, "M", "F"]:
        early, late = [visible(sample(data, p, sex)) for p in (0, 2)]
        assert all(z.site.startswith("Playa Miller") for z in late)
        pm = [z for z in early if z.site.startswith("Playa Miller")]
        for field in ("healed", "cranial"):
            u, x, y = [rate(g, field) for g in (early, pm, late)]
            tipping = (u * len(early) - y * len(pm)) / (len(early) - len(pm))
            print(
                sex or "all",
                field,
                *(
                    f"{float(i):.5f}"
                    for i in (u - y, u - x, x - y, (u - x) / (u - y), tipping)
                ),
            )
    early, late = [visible(sample(data, p)) for p in (0, 2)]
    pm = [z for z in early if z.site.startswith("Playa Miller")]
    print(
        "PM strict early/late two-sided Fisher",
        f"{fisher_exact([[sum(z.healed for z in g), sum(not z.healed for z in g)] for g in (pm, late)]).pvalue:.5f}",
    )
    print("early mix held fixed, assumed other late rate then standardized late rate")
    for q in (F(0), F(1, 10), F(1, 4), F(3, 10), F(1)):
        print(
            f"{float(q):.2f} {float((len(pm) * rate(late, 'healed') + (len(early) - len(pm)) * q) / len(early)):.5f}"
        )


def interaction(data, field):
    # Four group sizes, fixed injury margins by sex and period.
    from math import comb, prod

    groups = [visible(sample(data, p, s)) for p in (0, 2) for s in ("M", "F")]
    sizes = [len(g) for g in groups]
    obs = [sum(getattr(z, field) for z in g) for g in groups]

    def weight(x):
        return prod(
            comb(n, k) if 0 <= k <= n else 0 for n, k in zip(sizes, x, strict=True)
        )

    a, b, c, d = obs
    weights = [
        weight([a + i, b - i, c - i, d + i]) for i in range(-a, sizes[0] - a + 1)
    ]
    return F(sum(v for v in weights if v <= weight(obs)), sum(weights))


def report(data):
    print(
        "sex by endpoint period, exact conditional two-sided, strict then any cranial",
        *(f"{float(interaction(data, k)):.5f}" for k in ("healed", "cranial")),
    )
    locality(data)
    print(
        "period sex n any-trauma acute visible cranial strict-healed cranial-with-acute"
    )
    for p, sex in product(range(3), [None, "M", "F"]):
        x = sample(data, p, sex)
        v = visible(x)
        print(
            p,
            sex or "all",
            len(x),
            sum(z.positive for z in x),
            sum(z.acute for z in x),
            len(v),
            sum(z.cranial for z in v),
            sum(z.healed for z in v),
            sum(z.cranial and z.acute for z in v),
        )
    print(
        "early vs late strict healed, visible and pooled standardization, any cranial, exact 2-sided p for strict"
    )
    for sex in [None, "M", "F"]:
        a, b = [visible(sample(data, p, sex)) for p in (0, 2)]
        u, v = [rate(g, "healed") for g in (a, b)]
        print(
            sex or "all",
            *(
                f"{float(z):.4f}"
                for z in (u, v, *standard(a, b), rate(a, "cranial"), rate(b, "cranial"))
            ),
            f"{fisher_exact([[sum(z.healed for z in g), sum(not z.healed for z in g)] for g in (a, b)]).pvalue:.5f}",
        )
        for label, x in [("cranium", "Cranium"), ("complete", "Complete")]:
            print(
                label,
                *[
                    str(sum(z.healed for z in g if z.kind == x))
                    + "/"
                    + str(sum(z.kind == x for z in g))
                    for g in (a, b)
                ],
            )
        print(
            "drop one site: early minus late strict range then early strict/all minus late any cranial/all"
        )
        y, w = [sample(data, p, sex) for p in (0, 2)]
        sites = {z.site for z in y + w}
        for strict in (True, False):
            diffs = []
            for s in sites:
                c, d = [[z for z in g if z.site != s] for g in (y, w)]
                diffs.append(
                    rate(visible(c), "healed") - rate(visible(d), "healed")
                    if strict
                    else rate(c, "healed") - rate(d, "cranial")
                )
            print(len(sites), f"{float(min(diffs)):.4f} {float(max(diffs)):.4f}")
    print(
        "period sites, largest site share, Playa Miller visible and healed, acute/all outside largest site"
    )
    for p in range(3):
        a = sample(data, p)
        counts = Counter(z.site for z in a)
        s, n = counts.most_common(1)[0]
        q = visible([z for z in a if z.site.startswith("Playa Miller")])
        rest = [z for z in a if z.site != s]
        print(
            p,
            len(counts),
            n,
            len(a),
            len(q),
            sum(z.healed for z in q),
            sum(z.acute for z in rest),
            len(rest),
        )


if __name__ == "__main__":
    report(read(sys.argv[1]))
