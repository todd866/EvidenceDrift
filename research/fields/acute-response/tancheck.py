"""Table 1 and Figure 3 of Tan et al. Run beside girows.py."""

from contextlib import redirect_stdout
from io import StringIO
from scipy.stats import beta
import numpy as np

with redirect_stdout(StringIO()):
    from girows import pool, read, txt
t = read(6497823, "fb552f75e0b754ccfb07fa173a89f522f6719051d2371043c9ab862e6f196662")
rr = list(t.find(".//table-wrap").iter("tr"))[1:]
assert len(rr) == 32
# PDF page 5, top down. Each token holds estimate, low, high in percent.
# 100 is written with three digits. SHA256 cfb74549e82831b34bdcb85d578db6faccbba4d970e86e1d8ef4795f5e41cabb
se = """726280 746483 837590 685777 836594 9783100 704688 857791
826892 544067 605070 857393 413251 726280 817288 836594
908395 989399 726380 827489 684983 817188 716081 453555
9995100 544463 755191 805694 805694 674783 766187 888094""".split()[::-1]
sp = """817288 908296 766784 857792 634480 402359 654185 564766
825796 867494 817288 453258 888093 685877 625272 907398
524361 817388 806491 736381 745588 695878 827190 877993
211429 857791 603681 502773 755191 937899 806690 564666""".split()[::-1]
assert len(se) == len(sp) == len(rr)
rows = {}
mismatches = []
keys = {}


def ci(x, n):
    return (
        100 * x / n,
        100 * beta.ppf(0.025, x, n + 1 - x),
        100 * beta.ppf(0.975, x + 1, n - x),
    )


for i, (r, s, f) in enumerate(zip(rr, se, sp), 1):
    cells = [txt(a) for a in r.findall("td")]
    import re

    if "et al" in txt(r):
        source = i
    marker = re.search(r"\d{7}", txt(r))
    if marker:
        keys.setdefault((source, marker.group()), []).append(i)
    n, m = map(int, cells[-3].split("/"))
    a, b = map(float, cells[-2:])
    x, y = int(n * a + 0.5), int(m * b + 0.5)
    rows[i] = (x, m - y, y, n - x)
    for h, d, u in [(x, n, s), (y, m, f)]:
        expected = (int(u[:2]), int(u[2:4]), int(u[4:]))
        for j, delta in enumerate(np.array(ci(h, d)) - expected):
            if abs(delta) > 0.500001:
                mismatches.append((i, h, d, j))
assert mismatches == [(8, 22, 105, 2)]
assert rows[15] == (118, 23, 98, 3)
print("TP FP TN FN", np.sum(list(rows.values()), axis=0))
pairs = [v for v in keys.values() if len(v) == 2]
assert pairs == [[2, 3], [7, 8], [19, 20]]
assert "0000520" in txt(rr[22]) and "0000521" in txt(rr[23])


def delta(pair):
    a, b = pair
    assert "Tissues" in txt(rr[a - 1]) and "Plasma" in txt(rr[b - 1])

    def rates(i):
        return np.array([float(txt(c)) for c in rr[i - 1].findall("td")[-2:]])

    return rates(b) - rates(a)


for group in [pairs, pairs + [[23, 24]]]:
    diff = np.array(list(map(delta, group)))
    print(
        "paired",
        diff,
        "mean",
        diff.mean(0),
        "leave one out",
        [(diff.sum(0) - x) / (len(group) - 1) for x in diff],
    )
o = read(7345955, "2d5a161a9efb67e9bfc28470447070a734a87cddad6e2f30c61f95872060b4cb")
table = list(o.find('.//table-wrap[@id="tab2"]').iter("tr"))
pos = next(j for j, r in enumerate(table) if "0001017" in txt(r))


def counts(j):
    r = table[pos + j]
    assert "Plasma" in txt(r)
    a, b = [int(121 * float(txt(c)) + 0.5) for c in r.findall("td")[2:4]]
    return a, 121 - b, b, 121 - a


plasma = {15: counts(1), 16: counts(3)}
assert set(plasma.values()) == {(92, 5, 116, 29), (82, 12, 109, 39)}
assert "0.794" in txt(table[pos]) and "0.811" in txt(table[pos])
for group, sub in {
    "all": list(rows),
    "gastric": [i for i, r in enumerate(rr, 1) if "GC" in txt(r)],
    "other": [i for i, r in enumerate(rr, 1) if "Tissues" not in txt(r)],
    "tissue": [i for i, r in enumerate(rr, 1) if "Tissues" in txt(r)],
}.items():
    print(group, len(sub))
    for scenario, alt in [
        ("printed", {}),
        ("digit", {15: (96, 23, 98, 25)}),
        ("plasma", plasma),
        ("omit", {15: None, 16: None}),
    ]:
        sample = [alt.get(i, rows[i]) for i in sub if alt.get(i, rows[i])]
        est = pool(sample, 40)
        assert max(abs(est - pool(sample, 64))) < 0.0001
        print(scenario, np.round(est, 6))
