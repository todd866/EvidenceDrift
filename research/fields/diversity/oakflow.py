"""Aggregate checks of published Oakhurst statistics. No genotypes or records saved."""
from collections import Counter
from fractions import Fraction as Q
import hashlib
from io import BytesIO
from itertools import combinations
from math import comb
import subprocess

import openpyxl

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11541196.1/41559_2024_2532_MOESM2_ESM.xlsx"
SHA = "7bb9fdd8b63e381103ba7b99c6e643f67a37dc41f51b49d99f9375e64cfcc2ef"


def rows(book, sheet):
    return [r for r in list(book[sheet].values)[2:] if len(r) > 1 and r[0]]


def holm(values):
    out, high = {}, 0
    for i, key in enumerate(sorted(values, key=values.get)):
        high = max(high, (len(values)-i)*values[key])
        out[key] = min(high, 1)
    return out


def conservative(data):
    # Half a last place on six-decimal estimates and SEs. Worst positive covariance.
    return (sum(a for a,b in data)-len(data)*.0000005)/(sum(b for a,b in data)+len(data)*.0000005)


def affinity(book):
    ref = {r[0].removesuffix(".SG") for r in rows(book,"S26") if r[2]=="SA_LSA"}
    data = rows(book,"S7")
    oak = [r for r in data if r[2].startswith("OAK")]
    other = [r for r in data if r[2] in ref]
    assert len(oak)==9 and len(ref)==len(other)==4
    assert len(set(r[2] for r in oak+other))==13
    print("sample N positive Z>3 Z<=3 mean_F4 max_mean_SE lower_ratio min_omit_ratio")
    for group, part in [("Oakhurst",oak),("published",other),("all",oak+other)]:
        assert all(r[0].startswith("Khomani") and r[1].startswith("Ju_hoan") for r in part)
        assert all(r[3].startswith("Chimp.REF") for r in part)
        pairs = [(r[4],r[5]) for r in part]
        n = len(part)
        for r in part:
            a,b,z = r[4:7]
            assert abs(a-z*b) <= .0000005*(1+abs(z))+.0005*(b+.0000005)
        low = sorted(r[6] for r in part if r[6]<=3)
        print(group,n,sum(a>0 for a,b in pairs),n-len(low),low,
              f"{sum(a for a,b in pairs)/n:.8f}",f"{sum(b for a,b in pairs)/n:.8f}",
              f"{conservative(pairs):.4f}",
              f"{min(conservative(pairs[:i]+pairs[i+1:]) for i in range(n)):.4f}")
    order = sorted(oak,key=lambda r:r[7])
    print("Oakhurst Z<=3 among two smallest SNP counts",sum(r[6]<=3 for r in order[:2]))


def tests(book):
    entries = rows(book,"S8")
    values = {frozenset((a,b)):v for a,b,v in entries}
    names = set.union(*(set(k) for k in values))
    assert len(names)==9 and len(values)==len(entries)==36 and all(len(k)==2 for k in values)
    oak = {s for s in names if s.startswith("Oakhurst")}
    late = {s for s in names if s.startswith("South_Africa_2000")}
    assert len(oak)==3 and len(late)==2
    old = oak|late
    adjusted = holm(values)
    print("workbook p cells equal to zero",sum(v==0 for v in values.values()))
    print("family n min_p max_p nominal_1% nominal_5% Holm36_5%")
    families = {"same_site":lambda k:k<=oak, "across_time_site":lambda k:k<=old and len(k&oak)==1,
                "east_west":lambda k:k<=late, "older":lambda k:k<=old,
                "older_recent":lambda k:len(k&old)==1, "recent":lambda k:not k&old}
    for name,keep in families.items():
        keys = [k for k in values if keep(k)]
        p = [values[k] for k in keys]
        print(name,len(p),f"{min(p):.7g}",f"{max(p):.7g}",sum(x<.01 for x in p),
              sum(x<.05 for x in p),sum(adjusted[k]<.05 for k in keys))
    print("largest adjusted older_recent",max(adjusted[k] for k in values if len(k&old)==1))
    print("pooled groups and total individuals",len(old),sum(int(s.split(" = ")[1][:-1]) for s in old))
    k = sum(v<.05 for edge,v in values.items() if edge<=old)
    assert k==8
    print("independent tail",float(sum(Q(comb(10,j)*19**(10-j),20**10) for j in range(k,11))))
    # One special outcome per eight-edge set, plus 675 null outcomes.
    hits = Counter(i for chosen in combinations(range(10),8) for i in chosen)
    assert set(hits.values())=={36}
    print("dependent construction",Q(36,720),Q(comb(10,8),720))


if __name__ == "__main__":
    raw = subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","90",URL])
    assert hashlib.sha256(raw).hexdigest()==SHA
    book = openpyxl.load_workbook(BytesIO(raw),read_only=True,data_only=True)
    affinity(book)
    tests(book)
