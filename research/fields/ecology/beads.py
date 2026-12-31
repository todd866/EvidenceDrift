"""Aggregate comparisons from Miller & Wang's archived CSV. Python 3.11+."""
import csv
import hashlib
from collections import defaultdict, Counter
from itertools import combinations
import io
from statistics import mean
import subprocess
from fractions import Fraction as Q

URL = ("https://raw.githubusercontent.com/alsjmonsoon/Ostrich-egg-shell-bead-data/"
       "0367c8dc0ade05b6999da748f701429c4f11d047/OstrichEggShellBeads_Miller%26Wang.csv")
SHA = "60be5e6b1f1f5711fb649c97140e453528a74ca2f3541e22a88b102b13431aad"


def data():
    raw = subprocess.check_output(["curl", "-fsSL", "--retry", "2", URL])
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Check file revision")
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    assert rows[0][9:12] == ["Phase", "Bead diameter (mm)", "Aperture diameter (mm)"]
    full = [r for r in rows[1:] if any(r)]
    assert len(full) == 1516
    print("phase region rows missing diameter or hole")
    result = defaultdict(list)
    for phase in ("1","2","3"):
        for region in ("Eastern Africa", "Southern Africa"):
            group = [r for r in full if r[9] == phase and r[4] == region]
            both = [r for r in group if all(x not in ("N/A","") for x in r[10:12])]
            print(phase, region[0], len(group), len(group)-len(both))
            for site_rows in group:
                if phase != "2":
                    result[phase+"all",region[0]].append((site_rows[2], Q(site_rows[10])))
            for r in both:
                d,h = map(Q,r[10:12])
                assert d > h > 0
                result[phase,region[0]].append((r[2],d,h,(d-h)/2))
    return result


def centres(rows):
    sites = defaultdict(list)
    for site,*x in rows:
        sites[site].append(x)
    return {s: tuple(map(mean,zip(*g))) for s,g in sites.items()}


def split(values, n):
    return mean(values[:n])-mean(values[n:])


def tail(values, n):
    # Reference enumeration, keeping site vectors intact.
    target = abs(split(values,n))
    diffs = [(sum(g)/n - (sum(values)-sum(g))/(len(values)-n))
             for g in combinations(values,n)]
    return sum(abs(x)>=target for x in diffs), len(diffs)


def fmt(vals):
    return " ".join(f"{float(x):.4f}" for x in vals)


def contrast(e, s, cap):
    def region(rows):
        counts = Counter(x[0] for x in rows)
        weights = {k:min(cap,v) for k,v in counts.items()}
        return sum(weights[k]*v[0] for k,v in centres(rows).items())/sum(weights.values())
    return region(e)-region(s)


def manova(e,s):
    # Two groups and two outcomes. Form within- and between-group SSCP.
    groups = [[x[1:3] for x in g] for g in (e,s)]
    mu = [tuple(map(mean,zip(*g))) for g in groups]
    dx,dy = (a-b for a,b in zip(*mu))
    w = [(x-a,y-b) for g,(a,b) in zip(groups,mu) for x,y in g]
    a,b,c = (sum(x*x for x,y in w),sum(x*y for x,y in w),sum(y*y for x,y in w))
    n = len(w)
    t = Q(len(e)*len(s),n)*(c*dx**2-2*b*dx*dy+a*dy**2)/(a*c-b*b)
    f = t*(n-3)/2
    return t/(1+t),f,float(1+t)**(-(n-3)/2)


if __name__ == "__main__":
    r = data()
    print("phase I Pillai F p",fmt(manova(r["1","E"],r["1","S"])))
    for region in "ES":
        print("I and III sites shared",region,sorted(set(centres(r["1",region])) &
                                                      set(centres(r["3",region]))))
    for phase in ("1","3"):
        e,s = r[phase,"E"],r[phase,"S"]
        a,b = centres(e),centres(s)
        print("phase",phase,"site n outer hole radial_proxy")
        for group in (e,s):
            counts = Counter(x[0] for x in group)
            for name,v in sorted(centres(group).items()):
                print(name,counts[name],fmt(v))
        for groups,label in [((e,s),"bead"),((list(a.values()),list(b.values())),"site")]:
            print(label,"east minus south",fmt(mean(row[j] for row in groups[0])-
                                               mean(row[j] for row in groups[1])
                                               for j in (-3,-2,-1)))
        for j,label in enumerate(("outer","hole","radial")):
            v = [x[j] for x in [*a.values(),*b.values()]]
            n = len(a)
            drops = [split(v[:i]+v[i+1:],n-(i<n)) for i in range(len(v))]
            print(label,"drop_one_site",fmt([min(drops),max(drops)]),"tail",*tail(v,n))
        print("smallest eastern minus largest southern outer mean",
              fmt([min(v[0] for v in a.values())-max(v[0] for v in b.values())]))
    print("weight cap, I gap, III gap, change in gap")
    for cap in (1,2,3,5,10,17):
        i,iii = [contrast(r[p,"E"],r[p,"S"],cap) for p in ("1all","3all")]
        print(cap,fmt([i,iii,iii-i]))
    for phase in ("1all","3all"):
        e,s = [centres(r[phase,k]) for k in "ES"]
        low,high = min(e.values())[0],max(s.values())[0]
        print(phase, "min east, max south, difference",fmt([low,high,low-high]))
