"""Table I feasibility and conditional sensitivity. No patient records."""

from hashlib import sha256
from urllib.request import urlopen
from pathlib import Path
from xml.etree import ElementTree
from itertools import product
from scipy.stats import chi2_contingency, fisher_exact


def margins():
    file = "PMC5588169.1.xml"
    raw = (
        Path(file).read_bytes()
        if Path(file).exists()
        else urlopen(
            "https://pmc-oa-opendata.s3.amazonaws.com/PMC5588169.1/" + file, timeout=45
        ).read()
    )
    if (
        sha256(raw).hexdigest()
        != "4812b6f50451597dafbd098f5e40889fd8b829a62adf3fa849cc8d3ecba1a5f5"
    ):
        raise ValueError("XML hash")
    t = ElementTree.fromstring(raw).find(".//table-wrap[@id='tI-ol-0-0-6532']")
    rows = [[" ".join("".join(c.itertext()).split()) for c in r] for r in t.iter("tr")]
    assert [a.split(",")[0] for a in rows[0][1:3]] == ["NEDD4+", "NEDD4−"]

    def counts(title, first, second):
        (j,) = [i for i, r in enumerate(rows) if r[0] == title]
        assert [r[0] for r in rows[j + 1 : j + 3]] == [first, second]
        return [tuple(int(s.split()[0]) for s in r[1:3]) for r in rows[j + 1 : j + 3]]

    low, high = counts("Tumor node metastasis stage", "I+II", "III+IV")
    yes, no = counts("Lymph node metastasis", "Yes", "No")
    totals = tuple(map(sum, zip(low, high)))
    assert totals == tuple(map(sum, zip(yes, no))) == (55, 23)
    return totals, low, high, yes, no


def pvals(a, b):
    x = [[a, b], [55 - a, 23 - b]]
    return chi2_contingency(x, correction=False).pvalue, fisher_exact(x).pvalue


if __name__ == "__main__":
    totals, low, high, yes, no = margins()
    print(totals, low, high, yes, no)
    for A, N in product([high, low], [yes, no]):
        print(
            "advanced,positive,minimum conflicts",
            A,
            N,
            sum(max(0, n - a) for a, n in zip(A, N)),
        )
    # Enumerate all joint tables by their early/positive cell, holding both margins.
    possible = [
        range(max(0, n - a), min(n, t - a) + 1) for t, a, n in zip(totals, high, yes)
    ]
    gaps = [x + y for x, y in product(*possible)]
    print("possible tables, conflict range", len(gaps), min(gaps), max(gaps))
    # Minimum unit changes to these four event counts under containment.
    choices = []
    for t, a, n in zip(totals, high, yes):
        opts = [
            (abs(i - a) + abs(j - n), i, j) for i in range(t + 1) for j in range(i + 1)
        ]
        best = min(opts)[0]
        choices.append([(i, j) for k, i, j in opts if k == best])
    assert all(i == j for group in choices for i, j in group)
    scenarios = [(i, j, *pvals(i, j)) for (i, _), (j, _) in product(*choices)]
    print("minimum-change scenarios", len(scenarios))
    for k in [2, 3]:
        print(
            "extremes",
            min(scenarios, key=lambda r: r[k]),
            max(scenarios, key=lambda r: r[k]),
        )
        print("below .05", sum(r[k] < 0.05 for r in scenarios))
    print("original node, stage", pvals(*yes), pvals(*high))
