"""Aggregate comparisons from the mechanical columns of Cormier (2009), Table 8."""
import hashlib
from itertools import combinations
from pathlib import Path
from statistics import median
import sys
import pymupdf

PIN = "4133d37fd817a0e0d33b7789994e454af04866ae9555fce738862a5ac7998b49"


def read(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=PIN:
        raise ValueError("Unexpected dissertation version")
    rows = []
    with pymupdf.open(path) as doc:
        for i in [107,108]:
            words = doc[i].get_text("words")
            for x,y,_,_,t,*_ in words:
                if not (320<x<340 and t in ("Left","Right")):
                    continue
                values = [int(u) for a,b,_,_,u,*_ in sorted(words)
                          if 370<a<490 and abs(y-b)<1 and u.isdigit()]
                if len(values) not in (2,3):
                    raise ValueError("Check mechanical columns")
                rows.append(tuple(values))
    if len(rows)!=46:
        raise ValueError("Check row count")
    return rows


def flips(group,percent=0):
    # Require strict separation even at opposite extremes of each error box.
    def above(x,y):
        return x*(100-percent)>y*(100+percent)
    def reverse(a,b):
        return above(a[1],b[1]) and above(b[2],a[2])
    return sum(reverse(a,b) or reverse(b,a) for a,b in combinations(group,2))


def report(rows):
    observed = [r for r in rows if len(r)==3]
    print("tests, paired, peak range",len(rows),len(observed),
          min(r[1] for r in rows),max(r[1] for r in rows))
    for label,group in [('all',observed),('47 J',[r for r in observed if r[0]==47])]:
        n = len(group)
        print(label,"paired, onset range",n,min(r[2] for r in group),max(r[2] for r in group))
        print("median onset, peak, within-row ratio",median(r[2] for r in group),
              median(r[1] for r in group),round(median(r[1]/r[2] for r in group),4))
        print("strictly higher, at least double",sum(p>f for _,p,f in group),
              sum(p>=2*f for _,p,f in group))
        print("pairs, reversals at 0/5/10/20 percent",n*(n-1)//2,
              *(flips(group,e) for e in [0,5,10,20]))
        drop = len(observed)-19
        for k in sorted({1,drop}):
            counts = [flips(g) for g in combinations(group,n-k)]
            print("omit, subsets, pairs left, min/max reversals",k,len(counts),
                  (n-k)*(n-k-1)//2,min(counts),max(counts))


if __name__ == "__main__":
    report(read(sys.argv[1]))
