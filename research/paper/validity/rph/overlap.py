"""Paired pregnancy/loss margins. Counts are integer masses, never patient matches."""
from math import lcm
from bridge import fit
from fractions import Fraction as F

# Neha et al Table 4. (loss, clinical pregnancy, assigned), natural then control.
TRIALS = {
    "Greco": ((6,59,118),(8,57,118)),
    "Agha": ((1,33,85),(1,30,85)),
    "Huang": ((12,81,186),(17,86,219)),
    "Bellver": ((10,131,306),(11,103,285)),
    "COMPETE": ((37,285,448),(55,257,454)),
    "PnROVE": ((181,1302,2185),(224,1326,2191)),
}


def margins(arms):
    n=2*lcm(*(r[2] for r in arms))
    if not all(0<=e<=p<=total and total>0 for e,p,total in arms):
        raise ValueError("invalid nested margins")
    (x,a),(y,b)=[(e*(n//total),p*(n//total)) for e,p,total in arms]
    return n,a,b,x,y


def interval(arms,w):
    n,a,b,x,y=margins(arms)
    if not max(1,a+b-n)<=w<=min(a,b):
        raise ValueError("empty or impossible common stratum")
    return (F(max(0,x-a+w)-min(y,w),w),F(min(x,w)-max(0,y-b+w),w))


def witness(arms,w,upper):
    # State order: no clinical pregnancy, pregnant without loss, loss.
    interval(arms,w)
    n,a,b,x,y=margins(arms)
    i,j=(min(x,w),max(0,y-b+w)) if upper else (max(0,x-a+w),min(y,w))
    z=min(i,j)
    return ((n-a-b+w,b-w-y+j,y-j),
            (a-w-x+i,w-i-j+z,j-z),
            (x-i,i-z,z))


def crossover(arms,k=1):
    """Largest overlap admitting equal or higher natural-cycle risk.
    Impose a 1/k ceiling on loss among programmed-only pregnancies.
    """
    n,a,b,x,y=margins(arms)
    if not isinstance(k,int) or k<1 or x>y:
        raise ValueError("requires ordered marginal risks and a positive integer")
    w=min(a,b,b-k*(y-x))
    if w<max(1,a+b-n):
        return None
    # Feasibility at the proposed limit also requires enough room for
    # the remaining programmed losses under the ceiling.
    if k*max(0,y-min(x,w))>b-w:
        return None
    return w


def replay(den):
    rows=[(left[0],left[den],right[0],right[den]) for left,right in TRIALS.values()]
    return fit(rows,1,1,1)


def verify():
    from members import download
    from fertility import fetch
    import openpyxl
    from contextlib import closing
    from io import BytesIO
    from xml.etree import ElementTree as ET
    from collections import Counter
    totals=Counter()
    with closing(openpyxl.load_workbook(BytesIO(download("s010.xlsx")),read_only=True)) as wb:
        stream=wb["data"].values
        next(stream)
        for r in stream:
            group,p,l=r[1],r[38],r[39]
            if group not in (0,1) or not (l in (0,1) and p in (0,1) and l<=p):
                raise ValueError("non-nested or missing")
            totals[group,0]+=l
            totals[group,1]+=p
            totals[group,2]+=1
            totals[group,3]+=r[57]*p
    if tuple(tuple(totals[g,i] for i in range(3)) for g in (0,1))!=TRIALS["COMPETE"]:
        raise ValueError("COMPETE margins")
    print("ectopic among clinical pregnancies",totals[0,3],totals[1,3])
    t=ET.fromstring(fetch("PMC12821156","xml")).findall(".//table-wrap")[2]
    rows=[[" ".join("".join(c.itertext()).split()) for c in r] for r in t.findall(".//tr")]
    row,=[r for r in rows if r[0]=="Clinical pregnancy loss among clinical pregnancies"]
    for i,(e,p,n) in enumerate(TRIALS["PnROVE"]):
        if row[i+1].split()[0]!=f"{e}/{p}" or f"(n={n})" not in rows[1][i]:
            raise ValueError("PnROVE margins")


def report():
    for den in (2,1):
        print("denominator",den,replay(den))
    for name in ("COMPETE","PnROVE"):
        arms=TRIALS[name]
        n,a,b,x,y=margins(arms)
        print(name,"pregnancy",a/n,b/n,"loss",(x-y)/n)
        for w in (max(1,a+b-n),n//2,min(a,b)):
            print(w/n,tuple(map(float,interval(arms,w))))
        for k in (1,2,4):
            w=crossover(arms,k)
            if w is not None:
                print("cap",1/k,"overlap",w/n,"programmed only",(b-w)/n,
                      "either only",(a+b-2*w)/n)


if __name__=="__main__":
    verify()
    report()
