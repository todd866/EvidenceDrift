"""Reconstruct feasible count histograms from Table 3 of PMC12719581."""
from collections import Counter
from hashlib import sha256
from itertools import product
from math import comb, isqrt, sqrt
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

from scipy.stats import fisher_exact, t, ttest_ind_from_stats

DIGEST = "7d67c4683d93cf0f83e94a3af2c8bac889501a87818109c5683a65a4b7050db9"


def extract(xml):
    if sha256(xml).hexdigest() != DIGEST:
        raise ValueError("Table source changed, recheck row mapping")
    table = ET.fromstring(xml).findall(".//table-wrap")[2]
    rows = [[" ".join("".join(c.itertext()).split()) for c in r]
            for r in table.findall(".//tr")]
    for name, i, j in [("ED", 2, 23), ("readmission", 10, 24), ("reoperation", 18, 25)]:
        groups = []
        for col, n in enumerate((263, 40), 1):
            total = int(rows[i][col])
            any_event = int(rows[j][col].split()[0])
            mean, sd = rows[i+1][col].split(" ± ")
            scale = 10 ** len(mean.split(".")[1])
            if 2 * abs(int(mean.replace(".", "")) * n - total * scale) > n:
                raise ValueError("mean incompatible with total")
            groups.append((n, total, any_event, int(sd.replace(".", ""))))
        yield name, rows[i+1][3], groups


def histograms(n, total, positive, sd100):
    """Nonincreasing positive counts. Zeros implicit. Include both rounding ties."""
    def extend(k, s, q, cap):
        if k == 0:
            if s == q == 0:
                yield ()
            return
        if s < k or s > k * cap or q * k < s*s or q > cap*s or q < s:
            return
        if s == k:
            if q == s:
                yield (1,) * k
            return
        for x in range(min(cap, s-k+1, isqrt(q)), 1, -1):
            for tail in extend(k-1, s-x, q-x*x, x):
                yield (x,) + tail

    # q and total have equal parity. Sample variance = (n*q - total²)/(n*(n-1)).
    for q in range(total, total*total+1, 2):
        scaled = 40000 * (n*q - total**2)
        if max(0, 2*sd100-1)**2*n*(n-1) <= scaled <= (2*sd100+1)**2*n*(n-1):
            yield from extend(positive, total, q, total)


def permutation(x, y, nx, ny):
    """Exact two-sided absolute mean difference tail over patient relabellings."""
    hist = Counter({(0, 0): 1})
    for a, k in Counter(x+y).items():
        out = Counter()
        for (n, s), count in hist.items():
            for i in range(min(k, ny-n)+1):
                out[n+i, s+i*a] += count * comb(k, i)
        hist = out
    size, total = nx+ny, sum(x+y)
    diff = abs(sum(y)*size - ny*total)
    zeros = size - len(x+y)
    return sum(c*comb(zeros, ny-n) for (n, s), c in hist.items()
               if abs(s*size - ny*total) >= diff) / comb(size, ny)


def stats(v, n):
    return sum(v)/n, sqrt((sum(i*i for i in v)-sum(v)**2/n)/(n-1)), n


def audit(groups):
    (nx, _, a, _), (ny, _, b, _) = groups
    left, right = [list(histograms(*g)) for g in groups]
    if not left or not right:
        raise ValueError("no feasible histograms")
    results = []
    for x, y in product(left, right):
        m, s, _ = stats(x, nx)
        u, v, _ = stats(y, ny)
        pooled, welch = [ttest_ind_from_stats(m, s, nx, u, v, ny, equal_var=eq).pvalue
                         for eq in (True, False)]
        df = nx + ny - 2
        half = t.ppf(.975, df)*sqrt(((nx-1)*s*s+(ny-1)*v*v)/df*(1/nx+1/ny))
        results.append((pooled, welch, permutation(x, y, nx, ny), m-u-half, m-u+half))
    return ((len(left), len(right)), [(min(z), max(z)) for z in zip(*results)],
            fisher_exact([[a, nx-a], [b, ny-b]]).pvalue)


if __name__ == "__main__":
    source = (Path(sys.argv[1]) / "PMC12719581.xml").read_bytes()
    margins = []
    for label, reported, data in extract(source):
        sizes, intervals, binary = audit(data)
        print(label, reported, sizes, [(round(lo, 6), round(hi, 6))
                                      for lo, hi in intervals], round(binary, 6))
        margins.append([g[2] for g in data])
    x, y = zip(*margins)
    print("union risk difference", max(y)/40-sum(x)/263, sum(y)/40-max(x)/263)
