"""Reconcile Klasies taxon and mark tables. Assumptions in GIANTPREY.md."""
from fractions import Fraction as Q
import hashlib
from io import BytesIO
import re
import xml.etree.ElementTree as ET
import zipfile

from krmprey import fetch, table

URL = "https://static-content.springer.com/esm/art%3A10.1007%2Fs12520-026-02470-0/MediaObjects/12520_2026_2470_MOESM1_ESM.docx"
SHA = "ab1df23eda9025c850872b4be10d3671e1913bc8f1840ebb8e6740c93128ab0f"
PHASE = ("MSAI", "SASL", "SASU")


def supplement():
    data = fetch(URL)
    assert hashlib.sha256(data).hexdigest() == SHA
    with zipfile.ZipFile(BytesIO(data)) as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    return [[["".join(i.text or "" for i in c.findall(".//{*}t")).strip()
               for c in r.findall("{*}tc")] for r in t.findall("{*}tr")]
            for t in doc.findall(".//{*}tbl")]


def limits(n, cut, percussion, subset):
    # Number in subset bearing at least one mark class, one entry per class.
    assert 0 <= subset <= n and 0 <= cut <= n and 0 <= percussion <= n
    return max(0, max(cut, percussion)-(n-subset)), min(subset, cut+percussion)


def rates(bounds, n):
    return " ".join(f"{100*x/n:.3f}" for x in bounds)


def run():
    tables, main = supplement(), table(11)
    assert hashlib.sha256(repr(main).encode()).hexdigest() == "8059776edfddea5d3413038b417477fbc32e8991e9b84445a87238366728cd3c"
    s1, s2, s8, s13 = (tables[i-1] for i in (1,2,8,13))
    assert "Giant buffalo" in s1[14][2] and s1[14][1] == "BOV V"
    assert s2[4][2] == "BOV V" and "Rhino" in s2[5][2] and "Hippopotamus" in s2[6][2]
    # Table 11 row numbers (header = 0). Use labels as well as counts.
    large = (29,14,25,46)
    assert [main[i][-4] for i in large] == ["Giant buffalo","Rhino","Hippopotamus","BOV V"]
    assert main[45][-4] == "BOV IV/V" and main[20][-4] == "Cape fur seal"
    ordinary = (11,12,23,24,26,27,28,*range(30,46))
    groups = [ordinary,large,(6,15,16,17,21),(20,),None,(3,4,5),(1,2)]
    ids = sorted({i for g in groups if g for i in g})
    assert len(ids) == sum(len(g) for g in groups if g)
    print("matched rows Table 11 and S8", len(ids))
    for i in ids:
        assert main[i][-4] == s8[i+1][1]
        assert [int(x or 0) for x in main[i][-3:]] == [int(s8[i+1][k] or 0) for k in (2,6,10)]
    print("phase sample group N cut percussion union_min_max within_pct sample_pct")
    values, border = [], []
    for p, start in enumerate((2,13,24)):
        rows = s13[start:start+7]
        total = s13[start+7]
        sample = int(total[0].split("=")[1])
        fields = []
        for g, row in zip(groups, rows, strict=True):
            n = int(re.search(r"n=(\d+)", row[0])[1])
            if g:
                assert sum(int(main[i][-3+p] or 0) for i in g) == n
            c, m = map(int,row[1:3])
            assert c+m == int(row[3].split()[0])
            fields.append((n,c,m))
        assert list(map(sum,zip(*fields))) == [sample,int(total[1]),int(total[2])]
        assert sum(map(int,total[1:3])) == int(total[3].split()[0])
        border.append(int(main[45][-3+p] or 0))
        values.append(fields)
        for k, label in [(1,"large"),(3,"seal"),(5,"bird"),(6,"fish")]:
            n,c,m = fields[k]
            u = limits(n,c,m,n)
            print(PHASE[p],sample,label,n,c,m,*u,rates(u,n),rates(u,sample))
        n,c,m = fields[1]
        for label, ix in [("named_large",large[:3]),("giant_buffalo",(29,))]:
            subset = sum(int(main[i][-3+p] or 0) for i in ix)
            print(PHASE[p], label,subset,*limits(n,c,m,subset))
    print("reassign IV/V, possible within-large %")
    for p in (0,1):
        n,c,m = values[p][1]
        a,b,d = values[p][0]
        lo,hi = limits(n,c,m,n)
        x,y = limits(a,b,d,border[p])
        print(PHASE[p],border[p],rates((lo+x,hi+y),n+border[p]))
    print("extra marked middle fragments needed to exceed early minimum")
    for early in range(border[0]+1):
        n,c,m = values[0][1]
        a,b,d = values[1][1]
        for added in range(border[1]+1):
            if Q(b+d+added,a+added) > Q(max(c,m),n+early):
                print("early unmarked reassigned",early,"middle marked reassigned",added)
                break


if __name__ == "__main__":
    run()
