"""Tian et al. figures 10 and 16. Each tuple is events and total, surgery first."""
from pathlib import Path
import re
import subprocess
import sys
from xml.etree import ElementTree as ET
from crossbat import check

from math import sqrt,log,exp
def mh(rows):
    """MH centre for Q, inverse-variance moment denominator, log RR random effects."""
    if len(rows)<2:
        raise ValueError("need two rows")
    terms=[]
    for a,n,b,m in rows:
        if not (0 <= a <= n and 0 <= b <= m and n*m > 0) or a+b in (0,n+m):
            raise ValueError("uninformative or invalid arm counts")
        if min(a,n-a,b,m-b)==0:
            a,n,b,m=a+.5,n+1,b+.5,m+1
        terms.append((log((a/n)/(b/m)),1/a-1/n+1/b-1/m,a*m/(n+m),b*n/(n+m)))
    center=log(sum(t[2] for t in terms)/sum(t[3] for t in terms))
    q=sum((d-center)**2/v for d,v,*_ in terms)
    w=sum(1/v for d,v,*_ in terms)
    tau=max(0,(q-len(rows)+1)/(w-sum(1/v**2 for d,v,*_ in terms)/w))
    ws=sum(1/(v+tau) for d,v,*_ in terms)
    mu=sum(d/(v+tau) for d,v,*_ in terms)/ws
    return tuple(round(x,8) for x in (exp(mu),exp(mu-1.96/sqrt(ws)),exp(mu+1.96/sqrt(ws)),q,tau))

fig16 = [(3,20,0,29),(5,72,2,69),(9,18,5,211)]
fig10 = [(8,20,0,29),(15,40,5,37),(23,72,10,69),(9,18,21,211),(2,8,1,38),(2,23,5,34)]


def audit(folder):
    path = folder / "bmjopen-2016-013298supp_appendix.pdf"
    raw = subprocess.check_output(["pdftotext","-layout",str(path),"-"]).decode()
    extracted = []
    for s in raw.split("Table S3·")[1:]:
        m,n = map(int,re.search(r"Non-Surgical\s+\(n=(\d+)\)\s+Surgical\s+\(n=(\d+)\)",s).groups())
        b,a = map(int,re.search(r"Unplanned surgery\s+(\d+) \(\d+\)\s+(\d+) \(\d+\)",s).groups())
        extracted.append((a,n,b,m))
    check(extracted==[(5,73,2,72),(5,18,9,212)], "check appendix arm order")
    print("events Fig 16",mh(fig16),"swap counts only",mh(fig16[:2]+[(5,18,9,211)]),
          "S3 denominators",mh(fig16[:1]+extracted))
    print("events Fig 10",mh(fig10),"drop later and use main Table 2 and S2",
          mh([fig10[0],(23,73,10,74),(9,18,21,212),*fig10[4:]]))
    doc = ET.parse(folder/"PMC11163742.1.xml")
    abstract=" ".join("".join(doc.find(".//abstract").itertext()).split())
    pvals = re.findall(r"P\s*=\s*([.\d]+)",abstract)
    check(pvals[:4]==["0.20","0.69","0.05","0.05"],"abstract p values")
    arms = {"Operative":0,"Non-operative":0}
    for tr in doc.findall(".//tr"):
        cells=["".join(c.itertext()).strip() for c in tr]
        for i,cell in enumerate(cells):
            if cell in arms:
                arms[cell]+=int(cells[i+1])
    print("events table totals",arms)
    check(sum(arms.values())==818,"article rows")


if __name__=="__main__":
    audit(Path(sys.argv[1]))
