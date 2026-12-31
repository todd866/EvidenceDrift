"""Reconcile aggregate ocular association tables. No genotypes."""
from collections import Counter
import hashlib
from io import BytesIO
import subprocess
from xml.etree import ElementTree
import openpyxl

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7081241.1/"


def fetch(file,sha):
    raw = subprocess.check_output(["curl","-fsSL","--retry","2",BASE+file])
    if hashlib.sha256(raw).hexdigest()!=sha:
        raise ValueError(file)
    return raw


def bh(ps,q=.01):
    k = max([0]+[j for j,p in enumerate(sorted(ps),1) if p<=q*j/len(ps)])
    return [p<=q*k/len(ps) for p in ps]


def join(main,extra):
    lookup = {(int(r[1]),int(r[2]),r[4]):r for r in main}
    assert len(lookup)==len(main)==len(extra)
    for r in extra:
        a = lookup.pop((r[1],r[2],r[4]))
        if r[0] is None:
            assert a[0]=="rs9366426" and a[3]==r[3]=="CASC15"
        else:
            assert a[0]==r[0]
        yield a,r
    assert not lookup


def summary():
    xml = fetch("PMC7081241.1.xml","a5d9ff6863e5c6a9f6cba7a4d0caa1a12d2a02f72832f04b130d02234f73a96a")
    book = fetch("42003_2020_802_MOESM5_ESM.xlsx","248341532a37468ac67542079bf2903fa5327326ebed014514c6827441043104")
    # Read first text only to exclude superscript footnotes.
    main = [[(c.text or "".join(c.itertext())).replace("−","-") for c in r]
            for r in ElementTree.fromstring(xml).findall(".//tbody/tr")]
    extra = [r for r in openpyxl.load_workbook(BytesIO(book),read_only=True,data_only=True).active.values
             if isinstance(r[1],int)]
    pairs = list(join(main,extra))
    assert len(pairs)==41
    print("matched, including blank SNP cell",len(pairs),sum(r[0] is None for a,r in pairs))
    both = [a for a,r in pairs if "NA" not in (a[6],a[9])]
    print("curvature cohorts paired, same sign",len(both),sum(float(a[6])*float(a[9])>0 for a in both))
    for p in (.05,.05/41,5e-8):
        print("both below",p,sum(max(float(a[7]),float(a[10]))<p for a in both))
    for j in (10,14):
        hits = bh([r[j] for r in extra])
        print("column",j+1,"BH hits, flag differences",sum(hits),
              sum(h!=(r[j+1]=="Yes") for h,r in zip(hits,extra)))
    pooled = bh([r[j] for j in (10,14) for r in extra])
    print("joint 82-test BH axial, refraction",sum(pooled[:41]),sum(pooled[41:]))
    for rank,r in enumerate(sorted(extra,key=lambda r:r[14]),1):
        if 13<=rank<=17:
            print("refraction",rank,r[0],r[14],f"{.01*rank/41:.7f}",r[15])
    print("axial refraction published",sorted(Counter((r[11],r[15]) for r in extra).items()))
    for flag in ("No","Yes"):
        selected = [r for r in extra if r[11]=="Yes" and r[15]==flag]
        print("axial hits refraction",flag,"same direction as curvature",sum(r[5]*r[8]>0 for r in selected))
        for r in sorted(selected,key=lambda r:abs(r[8]),reverse=True):
            print(r[0],r[3],r[4],f"{r[8]:+.4f}",f"{r[9]:.4f}")


if __name__=="__main__":
    summary()
