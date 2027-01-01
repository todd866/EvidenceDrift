"""Directed between-sex aggression in the DataverseNL Pan archive."""
from collections import Counter
import hashlib
from pathlib import Path
import sys
import tempfile
import openpyxl
import py7zr

HASH = "f054b566785d15de7513530be872bb4833fa85f6868d59315b463822329aa7e8"


def load(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=HASH:
        raise ValueError("unexpected archive")
    with tempfile.TemporaryDirectory() as work:
        file = "dyadic_complete.xlsx"
        with py7zr.SevenZipFile(path) as archive:
            archive.extract(path=work, targets=[file])
        wb = openpyxl.load_workbook(Path(work)/file, read_only=True, data_only=True)
        head,*rows = wb.active.values
        wb.close()
    assert head == ("Species","time.observed","recipient.age","aggressor.age",
                    "recipient.sex","aggressor.sex","direct_agg","contact_agg",
                    "inter_group","Group","Recipient","Aggressor")
    assert all(0<=r[7]<=r[6] and r[8]==0 for r in rows)
    return rows


def match(rows):
    by = {(r[9],r[11],r[10]):r for r in rows}
    assert len(by)==len(rows)
    for (group,x,y),r in by.items():
        s = by[group,y,x]
        assert r[1:6]==(s[1],s[3],s[2],s[5],s[4])
        if r[5]=="F" and r[4]=="M":
            yield group,r[6],s[6],r[7],s[7]


def total(pairs):
    return [sum(r[j] for r in pairs) for j in range(1,5)]


def compare(x,y):
    return (x>y)-(x<y)


def split(values):
    # Restrict to strata with both directions observed. Weight each direction
    # by its own act count, then separate mix and fraction differences.
    both = [(f,m,a,b) for f,m,a,b in values if min(f,m)>0]
    F,M,A,B = map(sum,zip(*both))
    within = sum((f/F+m/M)*(a/f-b/m)/2 for f,m,a,b in both)
    mix = sum((f/F-m/M)*(a/f+b/m)/2 for f,m,a,b in both)
    assert abs(within+mix-(A/F-B/M))<1e-10
    return F,M,A,B,A/F-B/M,within,mix


def describe(pairs):
    groups = sorted({p[0] for p in pairs})
    blocks = [total([p for p in pairs if p[0]==g]) for g in groups]
    f,m,a,b = total(pairs)
    print("mixed pairs, F and M acts, F and M contacts",len(pairs),f,m,a,b)
    print("F share of acts and of contacts, contact given F, given M",
          *(f"{v:.4f}" for v in (f/(f+m),a/(a+b),a/f,b/m)))
    for label,values in [("group",blocks),("pair",[p[1:] for p in pairs])]:
        for j in (0,2):
            signs = Counter(compare(v[j],v[j+1]) for v in values)
            print(label, "all" if j==0 else "contact", "F higher, tied, M higher",
                  signs[1],signs[0],signs[-1])
        x,y,i,j,d,w,mix = split(values)
        print(label,"both directions counts, pooled gap, within, mix (pp)",x,y,i,j,
              *(f"{v*100:.3f}" for v in (d,w,mix)))
        both = [v for v in values if min(v[:2])>0]
        signs = Counter(compare(i*y,j*x) for x,y,i,j in both)
        print(label,"contact fraction where both acted F higher, tied, M higher",
              signs[1],signs[0],signs[-1])
    omitted = [split([p[1:] for p in pairs if p[0]!=g])[5] for g in groups]
    print("pair within omit group min max pp %.3f %.3f"%(100*min(omitted),100*max(omitted)))
    shares = [(a-i)/(a+b-i-j) for x,y,i,j in blocks]
    print("omit one group F contact share %.4f %.4f"%(min(shares),max(shares)),
          "above half",sum(v>.5 for v in shares))
    biggest = max(blocks,key=lambda v:sum(v[2:]))
    print("largest group acts F M contacts F M",*biggest, "rest",
          *[x-y for x,y in zip((f,m,a,b),biggest)])
    print("largest group share of contacts %.4f"%(max(i+j for x,y,i,j in blocks)/(a+b)))


def main(path):
    rows = load(path)
    print("rows, minimum age, rows with either under seven",len(rows),
          min(min(r[2:4]) for r in rows),sum(min(r[2:4])<7 for r in rows))
    for age in (0,12):
        for sp in ("bonobo","chimp"):
            data = [r for r in rows if r[0]==sp and min(r[2:4])>age]
            print(sp,"age >",age,"all directed, contact",sum(r[6] for r in data),sum(r[7] for r in data))
            describe(list(match(data)))


if __name__=="__main__":
    main(sys.argv[1])
