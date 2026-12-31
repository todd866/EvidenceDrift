"""Reweight reported adze and flake counts. No fragment independence assumed."""
import sys
from fractions import Fraction as F
import pymupdf as pdf


def counts(path):
    with pdf.open(path) as d:
        text = " ".join(d[2].get_text().split())
        for check in ("(29/44, 66%)","(24/44)","(14/42)","Samoa (2/42, 5%)",
                      "Tutuila for eight","Seven adzes-flakes were removed",
                      "Only two lithics were recovered from the early chiefly center of Heketa"):
            assert check in text,check
        later = " ".join(d[3].get_text().split())
        assert all(t in later for t in ("J17","J03","J21","J20","Tutuila"))
    # p.10493, Samoa, other imports, local. Count possible imports as reported.
    return (2,14-2,42-14),(24,29-24,44-29)


def scale(before,after):
    a,b,c = before
    x,y,z = after
    return F(x*(b+c),a*(y+z))


def expected(before,n,multiplier):
    a,b,c = before
    weighted = (F(a)*multiplier,F(b),F(c))
    return tuple(n*w/sum(weighted) for w in weighted)


def allocations(k):
    for i in range(k+1):
        for j in range(k+1-i):
            yield i,j,k-i-j


def summary(early,late):
    a,b,c = early
    x,y,z = late
    print("Samoa, other imports, local",early,late)
    print("import shares",F(a+b,sum(early)),F(x+y,sum(late)))
    print("Samoa within imports",F(a,a+b),F(x,x+y))
    print("import shares after removing Samoa",F(b,b+c),F(y,y+z))
    print("Samoa odds vs other imports",F(b*x,a*y))
    print("Samoa odds vs local",F(c*x,a*z))
    k = scale(early,late)
    pred = expected(early,sum(late),k)
    print("multiplier",k,"expected",*pred,"pieces to reallocate",sum(abs(u-v) for u,v in zip(pred,late))/2)
    for label,row in (("omit Heketa",(x-1,y-1,z)),("omit eight Tutuila",(x-8,y,z))):
        print(label,"import share",F(sum(row[:2]),sum(row)),"multiplier",scale(early,row))
    alt = [tuple(i+j for i,j in zip(early,t)) for t in allocations(7)]
    weights = [scale(t,late) for t in alt]
    print("all surface allocations",len(alt),"multiplier range",min(weights),max(weights))
    print("max early import share",max(F(s+o,s+o+l) for s,o,l in alt))
    print("max early Samoa among imports",max(F(s,s+o) for s,o,l in alt))
    print("minimum later Samoa among imports from 5 contexts",F(5,5+y))
    print("maximum earlier Samoa among imports from >=3 other contexts",F(a,a+3))
    # Fragment sensitivity. A parent represented in two deposits counts once
    # only if the no-sharing assumption across contexts is relaxed.
    for cap in (1,2,3,4,5,8,24):
        lo = lambda n: (n+cap-1)//cap
        early_max = F(a+b,a+b+lo(c))
        late_min = F(max(5,lo(x))+lo(y),max(5,lo(x))+lo(y)+z)
        print("cap",cap,"earlier max vs later min import fraction",early_max,late_min)
    for n in (1,2,3,4,5):
        print("min later contexts",n,"min Samoa share of imports",F(n,n+y))




def workshops(path):
    # Read the three column blocks of the text layer in printed Table 6.4.
    with pdf.open(path) as d:
        text = " ".join(d[214].get_text().split())
        rows = text.split("Tula Valley ")[-1].split()
        assert len(rows)==42 and set(rows)=={"Low","High"}
        return tuple(tuple(int(x=="High") for x in rows[i:i+14])
                     for i in (0,14,28))


def production(table):
    p,t,s = table
    print("sites, high production, high time, high space, disagreements",
          len(p),sum(p),sum(t),sum(s),sum(a!=b for a,b in zip(t,s)))
    hi = sum(a*b for a,b in zip(p,s))
    lo = sum(s)-hi
    n,m = sum(p),len(p)-sum(p)
    print("associated in high and low production",hi,n,lo,m)
    for count in range(m+1):
        gap = F(hi,n)-F(count,m)
        print("additional low-production links",count,"gap",gap)
    print("exclude one high linked site",F(hi-1,n-1)-F(lo,m))
    print("rerate one and add two low links",F(hi-1,n)-F(lo+2,m))


if __name__=="__main__":
    summary(*counts(sys.argv[1]))
    production(workshops(sys.argv[2]))
