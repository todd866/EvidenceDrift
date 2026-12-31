"""Two conditional reconstructions of PMC10556924. No patient identifiers."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET

from scipy.stats import kruskal
from ankle import histograms
from panel_audit import trauma

N = (11, 21, 16)
ANY = (3, 15, 9)
COLS = ((0,0,0,2,0,0,0,2), (4,7,3,2,2,1,2,9), (2,4,2,4,0,0,1,4))
SHA = "7e87b03940bc2c1eb63d1f3f186c2337f317682a232e8d3afb729fa4e0f0ff9d"


def source_check(base):
    rows, pending = trauma(base)
    if pending or len(rows) != 116:
        raise ValueError("screen frame changed")
    hits = []
    for row in rows:
        key = row["id"]
        path = sorted(base.glob(key+".*xml"))[-1]
        raw = path.read_bytes()
        tables = ET.fromstring(raw).findall(".//table-wrap")
        for i, tab in enumerate(tables, 1):
            labels = [" ".join("".join(r[0].itertext()).split())
                      for r in tab.findall(".//tr") if len(r)]
            if any(re.search(r"\bany (?:complications?|adverse events?)\b", s, re.I)
                   for s in labels):
                hits.append((key, i))
        if key == "PMC10556924":
            if sha256(raw).hexdigest() != SHA:
                raise ValueError("review updated table before replay")
            def cells(i):
                return ["".join(c.itertext()).strip()
                        for c in tables[3].findall(".//tr")[i][2:5]]
            values = tuple(tuple(int(s.split()[0]) for s in cells(i))
                           for i in range(3, 11))
            if tuple(zip(*values)) != COLS or tuple(int(s.split()[0]) for s in cells(1)) != ANY:
                raise ValueError("category extraction mismatch")
    return sorted(hits)


def partitions(total, k, cap):
    if not k:
        if total == 0:
            yield ()
        return
    if k <= total <= k*cap:
        for x in range(min(cap, total-k+1), 0, -1):
            for tail in partitions(total-x, k-1, x):
                yield (x,) + tail


def feasible(v, cols):
    # Gale–Ryser inequalities for nonincreasing row degrees.
    return sum(v) == sum(cols) and all(
        sum(v[:i]) <= sum(min(i, j) for j in cols) for i in range(1, len(v)+1))


def category_groups():
    return [[v + (0,)*(n-k) for v in partitions(sum(c), k, len(c)) if feasible(v, c)]
            for c, k, n in zip(COLS, ANY, N)]


def moment_groups():
    # The AS mean fixes its histogram. Allow truncation of the AS SD.
    return [[(1,)+(0,)*10]] + [
        [v+(0,)*(n-k) for k in range(1, n+1) for v in histograms(n, total, k, sd)]
        for n, total, sd in [(21, 29, 186), (16, 17, 139)]]


def repeats(triple):
    return sum(x > 1 for group in triple for x in group)


@lru_cache(None)
def exact_pair(x, y):
    """Conditional two-sided rank sum, permutation of patients with tied counts."""
    n = len(y)
    hist = Counter({(0, 0): 1})
    low = observed = 0
    for value, k in sorted(Counter(x+y).items()):
        rank2 = 2*low + k + 1
        low += k
        observed += rank2*y.count(value)
        out = Counter()
        for (m, s), ways in hist.items():
            for i in range(min(n-m, k)+1):
                out[m+i, s+i*rank2] += ways*comb(k, i)
        hist = out
    center = n*(low+1)
    return sum(w for (m, s), w in hist.items()
               if n == m and abs(s-center) >= abs(observed-center))/comb(low, n)


def replay(groups, match_p=False):
    for v in product(*groups):
        if repeats(v) != 10:
            continue
        p = float(kruskal(*v).pvalue)
        if match_p and not .0085 <= p < .0095:
            continue
        yield v, p, exact_pair(v[1], v[2]), exact_pair(v[0], v[1])


def minimal_change(v):
    # Change zeros to ones to meet ANY, preserving all original positive counts.
    def amend(z, k):
        pos = sum(x > 0 for x in z)
        if pos > k:
            raise ValueError("requires removal")
        return z[:pos]+(1,)*(k-pos)+(0,)*(len(z)-k)
    return tuple(amend(z, k) for z, k in zip(v, ANY))


if __name__ == "__main__":
    print(source_check(Path(sys.argv[1])))
    for groups, match in [(moment_groups(), True), (category_groups(), False)]:
        results = list(replay(groups, match))
        print(list(map(len, groups)), len(results),
              sum(p < .05 for _, p, _, _ in results),
              [(min(z), max(z)) for z in list(zip(*results))[1:]])
        if match:
            print([float(kruskal(*minimal_change(v)).pvalue) for v, *_ in results])
