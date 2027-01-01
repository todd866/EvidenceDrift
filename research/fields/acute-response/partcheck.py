"""Same-cohort constraints for summary tables in papers cited by Tan et al."""

from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from itertools import combinations
import re, html, json
from pathlib import Path
from functools import lru_cache


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", s)).split())


def tables(s):
    for t in re.findall(r"<table\b.*?</table>", s, re.S):
        yield [
            [clean(c) for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", r, re.S)]
            for r in re.findall(r"<tr\b.*?</tr>", t, re.S)
        ]


# Tan reference, PMC, one-based table, N, precision, number of columns
spec = [
    (11, 6817246, 1, 115, 2, 1),
    (11, 6817246, 2, 102, 2, 1),
    (13, 5266807, 2, 76, 2, 1),
    (16, 5527481, 2, 102, 3, 2),
    (22, 5603500, 3, 60, 2, 2),
    (24, 13078270, 1, 56, 6, 1),
    (24, 13078270, 2, 45, 6, 1),
    (29, 6817158, 1, 102, 3, 1),
    (31, 5601662, 1, 102, 2, 1),
]


@lru_cache(None)
def get(k, i):
    p = Path(f"PMC{i}.source")
    u = f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{i}/"
    if k in (22, 31):
        u = f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml"
    return p.read_text() if p.exists() else urlopen(u, timeout=40).read().decode()


def extract(rows, N):
    groups = []
    for r in rows:
        if "±" in str(r) and len(r) > 1 and re.match(r"^\d+", r[1]):
            n = int(re.match(r"^\d+", r[1])[0])
            vals = [
                [x.replace(" ", "") for x in cell.split("±")]
                for cell in r
                if "±" in cell
            ]
            groups[-1].append([n, vals])
        elif "±" not in str(r):
            groups.append([])
    return [g for g in groups if sum(n for n, v in g) == N]


def bounds(group, j, eps, precision, center, mode):
    lo = hi = F(0)
    for n, vals in group:
        m, s = map(F, vals[j])

        # Use the coarser of column precision and actual display precision.
        def width(v):
            return max(eps, eps * 10**precision / 10 ** len(v.split(".")[1]))

        em, es = map(width, vals[j])
        if mode == "mean":
            lo += n * (m - em)
            hi += n * (m + em)
            continue
        w = {"SD": n - 1, "pop": n, "SE": n * (n - 1)}[mode]
        d = abs(m - center)
        lo += n * max(0, d - em) ** 2 + w * max(0, s - es) ** 2
        hi += n * (d + em) ** 2 + w * (s + es) ** 2
    return lo, hi


def check(groups, N, d, j, factor):
    eps = F(factor, 2 * 10**d)
    c = sum(n * F(v[j][0]) for n, v in groups[0]) / N
    for mode in ["mean", "SD", "pop", "SE"]:
        bs = [bounds(g, j, eps, d, c, mode) for g in groups]
        bad = sum(a > y or x > b for (a, b), (x, y) in combinations(bs, 2))
        miss = len(bs) - max(sum(a <= x <= b for a, b in bs) for x, y in bs)
        yield (bad, miss)


pins = {
    "11/1": "5450ccd9171277f9ceb91aa8584640e32c01937eade78c2a8409689749ff683b",
    "11/2": "b16e609a1034b1a5453862c186bc286f438228a03bb4c16eec9ea6493e15a151",
    "13/2": "5ef7ef29ff42d783ce6a567d5a93533a2b16ffe6d8f436453d63b04c0e67617d",
    "16/2": "5628a1d94928c847043369d6504973f708d901cef0d540e21e6f168b1c5c163c",
    "22/3": "8811b164899f9ea71d6416e0d1b13490eeadd3614527024209c4cdca5625e481",
    "24/1": "d4a097d584d38bbf7f65f5b91eb765b26c14fd3d1609d70865a9ff69020752c1",
    "24/2": "30a34950688a2563a262768133a428e932f542d2ead3eadcd892e9db2798169c",
    "29/1": "806c74f9170ec35988c61153258d4a34c3508cc572a2200bef8dad6be07a9029",
    "31/1": "c8456b58666521d4d8dee87f25f68f101f349d6e6849fe5be30d8ea845adf450",
}
for k, i, t, n, d, w in spec:
    groups = extract(list(tables(get(k, i)))[t - 1], n)
    assert sha256(json.dumps(groups).encode()).hexdigest() == pins[f"{k}/{t}"], (k, t)
    print("Tan reference, table", k, t)
    for j in range(w):
        print(
            len(groups),
            list(check(groups, n, d, j, 1)),
            [a for a, b in check(groups, n, d, j, 2)],
        )

from scipy.stats import ttest_ind_from_stats

# Positive and negative controls. Both partitions summarize 1, 1, 3, 3.
test = [
    [[2, [["1", "0"]]], [2, [["3", "0"]]]],
    [[2, [["2", "1.41421"]]], [2, [["2", "1.41421"]]]],
]
# Give all inputs five decimals so a wrong SD cannot hide in rounding.
for group in test:
    for _, vals in group:
        vals[0] = [f"{float(x):.5f}" for x in vals[0]]
assert [x[0] for x in check(test, 4, 5, 0, 1)][:2] == [0, 0]
test[1][0][1][0][1] = "0.00000"
assert [x[0] for x in check(test, 4, 5, 0, 1)][:2] == [0, 1]
s = get(16, 5527481)
r = list(tables(s))[1]
g = extract(r, 102)
data = [row for row in r if len(row) > 2 and "±" in row[2] and row[1].isdigit()]
for sem in (False, True):
    combined = []
    for equal in (True, False):
        stats = []
        for l, group in enumerate(g):
            for j in (0, 1):
                val = data[2 * l][3 + 2 * j].strip("*")
                p = float(val.replace("<", ""))
                args = []
                for n, vs in group:
                    a, b = map(float, vs[j])
                    args.extend([a, b * n**0.5 if sem else b, n])
                test = ttest_ind_from_stats(*args, equal_var=equal).pvalue
                stats.append(
                    (
                        max(0, test - p) if "<" in val else abs(test - p),
                        test < 0.05,
                        p < 0.05,
                    )
                )
        combined.append(stats)
        print(
            "SEM",
            sem,
            "equal variance",
            equal,
            "near",
            sum(d < 0.01 for d, x, y in stats),
            "nominal",
            sum(x for d, x, y in stats),
            "published",
            sum(y for d, x, y in stats),
            "different",
            sum(x != y for d, x, y in stats),
        )

    print(
        "closer of two tests within 0.01 (post hoc)",
        sum(min(x[0], y[0]) < 0.01 for x, y in zip(*combined)),
    )
