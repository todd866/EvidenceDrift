"""Check a threshold count against a rounded mean and sample SD."""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET


def half_unit(s):
    if not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", s):
        raise ValueError("expected printed decimal")
    return F(1, 2 * 10**len(s.partition(".")[2]))


def bound(n, below, threshold, mean, sd):
    """Conservative necessary condition. Equality at an open endpoint is allowed."""
    if n < 2 or not 0 <= below <= n or F(sd) < 0:
        raise ValueError("invalid count or SD")
    delta = F(mean) - threshold
    k = below if delta >= 0 else n - below
    gap = max(0, abs(delta) - half_unit(mean))
    ceiling = F(sd) + half_unit(sd)
    if k == n and gap:
        return float("inf"), True
    v = F(n*k, (n-1)*(n-k))*gap**2 if k < n else F(0)
    return sqrt(v), v > ceiling**2


def audit(path):
    from scipy.stats import ttest_ind_from_stats
    tables = ET.parse(path).findall(".//table-wrap")
    def rows(i):
        return [[" ".join("".join(c.itertext()).split()) for c in row]
                for row in tables[i-1].findall(".//tr")]
    def get(table, label):
        return next(row for row in rows(table) if row[0].startswith(label))
    def count(s):
        return int(s.split()[0])
    b = get(3, "One or both tuberosities")
    sizes = [count(get(2, x)[1]) for x in ("Excluded based", "Non-consenting", "Randomised")]
    if sizes != [117, 313, 250] or [count(b[i]) for i in (2,4,5)] != [69,229,193]:
        raise ValueError("selection counts changed")
    tub = [count(b[i]) for i in (2,4,5)]
    other = [n-x for n,x in zip(sizes,tub)]
    print("selection by tuberosity involvement", tub[2]/sum(tub), other[2]/sum(other))
    age = [[count(get(3, key)[i]) for i in (2,4,5)] for key in ("< 65", "≥ 65")]
    known = list(map(sum,age))
    missing = sum(sizes)-sum(known)
    if known != [249,412] or missing != 19:
        raise ValueError("age counts changed")
    print("age selection ranges", [(row[2]/(n+missing),row[2]/n) for row,n in zip(age,known)])
    for table, columns in [(3, [1,2,3,4,5,6]), (4,[1,2,4,5])]:
        stats = []
        for col in columns:
            n = int(next(row for row in rows(table) if row[0] == "N")[col])
            k = count(get(table, "< 65")[col])
            if k + count(get(table, "≥ 65")[col]) != n:
                raise ValueError("age denominators differ")
            mean, sd = re.fullmatch(r"([0-9.]+) \(([0-9.]+)\)", get(table,"Mean (SD)")[col]).groups()
            minimum, flag = bound(n,k,65,mean,sd)
            print(table, col, n,k,mean,sd,round(minimum,4),flag)
            if flag != (table == 4 and col in (1,2)):
                raise ValueError("unexpected age check")
            stats.append((float(mean),float(sd),n))
    for se in [False,True]:
        args = [v for m,s,n in stats[:2] for v in (m,s*sqrt(n) if se else s,n)]
        print("pooled t p, SE interpretation",se,ttest_ind_from_stats(*args).pvalue)
        if se:
            # A compatible unrounded difference using the same printed SEs.
            from scipy.stats import t
            diff = t.isf(.105/2,95)*4.4/abs(ttest_ind_from_stats(*args).statistic)
            print("possible mean pair",70.2-diff/2,70.2+diff/2)
            if [round(70.2+x*diff/2,1) for x in (-1,1)] != [68.0,72.4]:
                raise ValueError("incompatible means")
    for held in [250,563]:
        print("5 point tipping effect", held, (680*5-held*.75)/(680-held))


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
