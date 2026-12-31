"""Audit published aggregate contrasts. Read supplements in memory."""

import hashlib
import io
import re
import subprocess
from itertools import combinations
from statistics import mean, median

import openpyxl
import pymupdf
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def get(name, digest):
    url = (
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_" + name
    )
    data = subprocess.check_output(
        ["curl", "-fsSL", "--max-time", "120", "--retry", "2", url]
    )
    assert hashlib.sha256(data).hexdigest() == digest
    return data


book = openpyxl.load_workbook(
    io.BytesIO(
        get(
            "MOESM3_ESM.xlsx",
            "36502c78fbf0968fd7164f7f2b175c2a87503a00ca961b652e0e02ece9c6bd22",
        )
    ),
    read_only=True,
    data_only=True,
)
rows = list(book.worksheets[1].values)[2:30]


def site(v):
    return re.sub(r" \d+$", "", v[0].strip())


coast = {"Matjes River", "Gr. Brak Riv. Cave", "Cape St Francis", "Hartenbos"}


def age(v):
    lo, hi = sorted(map(int, re.findall(r"\d+", v[4])))
    return lo, hi


def gap(a, b, offset):
    x, y = age(a)
    u, v = age(b)
    return max(0, x - offset - v, u - y + offset)


print(
    "Table 1 | Cape shore / rest | entirely >2ka | smallest gap (yr) | maximum disjoint overlaps at offsets 0 200 400 600"
)
for label, keep in [
    ("all", lambda v: True),
    ("no Tobias", lambda v: site(v) != "Tobias Cave"),
    (">=1x", lambda v: float(v[16]) >= 1),
    ("diploid", lambda v: v[18] == "Yes"),
]:
    a, b = [
        [v for v in rows if keep(v) and (site(v) in coast) == flag]
        for flag in [True, False]
    ]

    def matches(offset, a=a, b=b):
        graph = csr_matrix([[gap(i, j, offset) == 0 for j in b] for i in a])
        return sum(maximum_bipartite_matching(graph) >= 0)

    print(
        label,
        [len(g) for g in (a, b)],
        [sum(age(v)[0] > 2000 for v in g) for g in (a, b)],
        min(gap(i, j, 0) for i in a for j in b),
        *[matches(t) for t in range(0, 601, 200)],
    )

sites = {v[1].strip(): site(v) for v in rows if v[18] == "Yes"}
sites["baa001"] = "Ballito Bay"
pairs = list(book.worksheets[15].values)[1:]
d = {frozenset(r[0].split(", ")): r[1:] for r in pairs}
assert len(d) == len(pairs) == 325 and len(set.union(*(set(k) for k in d))) == 26
print(
    "Table 15 max absolute difference from arithmetic mean (years), divergence and sd",
    *[
        round(max(abs(v[j] - mean(v[k : k + 2])) for v in d.values()), 5)
        for j, k in [(0, 2), (1, 4)]
    ],
)
within = [v for k, v in d.items() if k <= sites.keys()]
assert len(within) == 21
print(
    "within seven divergence range, sd range, median absolute J1-J2 difference (yr)",
    *[round(f(v[j] for v in within)) for j in [0, 1] for f in [min, max]],
    round(median(abs(v[2] - v[3]) for v in within)),
)
print("units | n | mean cross, mean shore, difference (yr) | labels >= observed")


def contrast(label, units):
    def distance(i, j):
        return mean(d[frozenset((x, y))][0] for x in units[i] for y in units[j])

    def stat(i):
        other = units.keys() - {i}
        return mean(distance(i, j) for j in other), mean(
            distance(j, k) for j, k in combinations(other, 2)
        )

    (loc,) = [i for i in units if sites[units[i][0]] == "Springbokvlakte"]
    x, y = stat(loc)
    print(
        label,
        len(units),
        round(x),
        round(y),
        round(x - y),
        sum(a - b >= x - y - 1e-6 for a, b in map(stat, units)),
    )


contrast("all", {k: [k] for k in sites})
contrast("new", {k: [k] for k in sites if k != "baa001"})
for drop in ["none", *sorted(set(sites.values()) - {"Springbokvlakte"})]:
    contrast(
        "sites omit " + drop,
        {s: [k for k in sites if sites[k] == s] for s in set(sites.values()) - {drop}},
    )

pdf = pymupdf.open(
    stream=get(
        "MOESM1_ESM.pdf",
        "b39e1dd6e6a1c7a06a5acae06740e1c938610c392a9a311abf3a26e6c65b234c",
    ),
    filetype="pdf",
)
page = pdf[31]
paths = page.get_drawings()
assert len(paths) == 312 and "Figure 5:" in page.get_text()
groups = [
    "Shum",
    "Yoruba",
    "Mandenka",
    "Bantu",
    "Mbuti",
    "Biaka",
    "Amhara",
    "Gumuz",
    "Dinka",
    "Hadza",
    "Malawi",
]
panels = []
for i in range(6):
    r = [a["rect"] for a in paths[i * 52 : i * 52 + 52]]
    zero = r[7].x0
    assert abs(zero - r[2].x0) < 0.01
    scale = (r[5].x0 - zero) / 0.015
    panel = []
    for j, g in enumerate(groups):
        bar, point = r[10 + j * 3], r[41 + j]
        assert any(
            t[4] == g and 0 < zero - t[0] < 100 and abs((t[1] + t[3]) / 2 - bar.y0) < 1
            for t in page.get_text("words")
        )
        assert (
            bar.height == 0
            and abs(point.y0 + point.y1 - 2 * bar.y0) < 0.03
            and abs(point.x0 + point.x1 - bar.x0 - bar.x1) < 0.03
        )
        panel.append(
            tuple(
                (v - zero) / scale for v in (bar.x0, (point.x0 + point.x1) / 2, bar.x1)
            )
        )
    panels.append(panel)
print(
    "SI Fig 5 | Matjes then recent comparison set | mean plotted f4 x1000, intervals below/above zero"
)
for j, g in enumerate(groups):

    def report(pp, j=j):
        vals = [p[j] for p in pp]
        return f"{1000 * mean(v[1] for v in vals):+.2f} {sum(v[2] < 0 for v in vals)}/{sum(v[0] > 0 for v in vals)}"

    print(g, report(panels[:3]), report(panels[3:]))
print(
    "closest interval endpoint to zero",
    format(min(abs(v[k]) for p in panels for v in p for k in (0, 2)), ".3g"),
)
for margin in [1e-5, 5e-5]:
    print(
        "endpoint within",
        margin,
        "of zero",
        [
            g
            for j, g in enumerate(groups)
            for p in panels
            if min(abs(p[j][k]) for k in (0, 2)) <= margin
        ],
    )

# Compare each site's mean distance to a reference outside the seven.
# Each bridge uses all 4 shore sites once on average at each end.
def edge(x,y):
    return d[frozenset((x,y))][0]


def balanced(groups, focal, reference=None):
    others=sorted(set(groups)-{focal})

    def distance(i,j):
        return mean(edge(x,y) for x in groups[i] for y in groups[j])

    raw=mean(distance(focal,j) for j in others)-mean(
        distance(i,j) for i,j in combinations(others,2))
    if reference is None:
        return raw
    def to_reference(i):
        return mean(edge(x,reference) for x in groups[i])
    return raw-to_reference(focal)+mean(to_reference(i) for i in others)


groups={s:sorted(k for k in sites if sites[k]==s) for s in sorted(set(sites.values()))}
refs=sorted(set.union(*(set(k) for k in d))-set(sites))
focal='Springbokvlakte'
print('Reference sensitivity: number, positive, min, median, max (model years)')
for drop in [None,'Matjes River']:
    units={s:ids for s,ids in groups.items() if s!=drop}
    values=[balanced(units,focal,r) for r in refs]
    print('omit',drop,len(values),sum(v>0 for v in values),
          *[round(f(values)) for f in (min,median,max)])
single=[balanced({**groups,'Matjes River':[k]},focal) for k in groups['Matjes River']]
print('One Matjes genome at a time: positive, min, mean, max',
      sum(v>0 for v in single),*[round(f(single)) for f in (min,mean,max)])
