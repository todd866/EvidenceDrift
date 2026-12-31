"""PMC13090252 Table 2 and second supplement. Counts, never patient rows."""
import csv
from pathlib import Path
from fractions import Fraction as F

N = {"Brabant": (1238, 51001-1238), "Utrecht": (920, 29737-920)}


def rows():
    with Path(__file__).with_name("thresholds.csv").open() as f:
        yield from csv.DictReader(f)


def interval(n, k):
    # Include exact half-unit ties in both directions to allow any tie policy.
    return range(max(0, ((2*k-1)*n+1999)//2000), min(n,(2*k+1)*n//2000)+1)


def options(r, predictive=True):
    a, b = N[r["region"]]
    sn, sp, un, ov = [int(F(r[key])*10) for key in ("sensitivity","specificity","under","over")]
    ppv, npv = [int(F(r[key])*1000) for key in ("ppv","npv")]
    for tp in interval(a,sn):
        for fp in interval(b,ov):
            if a-tp not in interval(a,un) or b-fp not in interval(b,sp):
                continue
            if predictive and (tp not in interval(tp+fp,ppv) or b-fp not in interval(a+b-tp-fp,npv)):
                continue
            yield tp,fp


def bounds(r, slots):
    """Envelope for severe cases among the top slots from a single cut."""
    a, b = N[r["region"]]
    if not 0 <= slots <= a+b:
        raise ValueError("bad volume")
    points = list(options(r,False))
    # Nested selection. Smaller list is a subset of larger regardless of internal order.
    return (min(max(0,slots-b,min(tp,slots-fp)) for tp,fp in points),
            max(min(a,slots,max(tp,slots-fp)) for tp,fp in points))


def audit():
    for r in rows():
        v = list(options(r,False))
        w = list(options(r))
        slots = 4510 if r["region"]=="Utrecht" else 13246
        print(r["region"],r["cut"],min(v),max(v),len(w),bounds(r,slots))


if __name__ == "__main__":
    audit()


def envelope(region, slots):
    limits = [bounds(r,slots) for r in rows() if r["region"]==region]
    return max(x for x,y in limits), min(y for x,y in limits)


def utility(r):
    """Difference from recorded Utrecht routes, in severe-case equivalents."""
    if r["region"] != "Utrecht":
        raise ValueError("validation only")
    p = F(r["cut"])
    values = [tp-648-(fp-3862)*p/(1-p) for tp,fp in options(r,False)]
    return min(values),max(values)


def auc_witness(captured):
    """Feasible aggregate rank blocks at a given top-4510 yield, allowing AUC .850.

    Use the printed sensitivity and specificity. Also respect predictive
    values except for the inconsistent NPV at 1.5%. Assume no ties.
    """
    if not 586 <= captured <= 641:
        raise ValueError("outside prefix envelope")
    a,b = N["Utrecht"]
    points = [(0,0),(captured,4510-captured),(784,10086),(840,14409),(a,b)]
    for r in rows():
        if r["region"]=="Utrecht":
            points.append(min(options(r,r["cut"]!="0.015")))
    points.sort(key=sum)
    target = round(F(85,100)*a*b)
    fixed = sum((x-u)*(b-y) for (u,v),(x,y) in zip(points,points[1:]))
    need = target-fixed
    blocks = []
    for (u,v),(x,y) in zip(points,points[1:]):
        pos, neg = x-u,y-v
        if min(pos,neg,need)<0:
            raise ValueError("non-monotone or unreachable")
        wins = min(need,pos*neg)
        # Put floor(wins/neg) positives before all negatives, one more
        # before the remainder, then all other positives after all negatives.
        blocks.append((pos,neg,wins))
        need -= wins
    if need:
        raise ValueError("AUC unreachable")
    return blocks


def band(region, low, high):
    """Severe fraction between two thresholds over compatible first-order rates."""
    from itertools import product
    cuts = {r["cut"]:r for r in rows() if r["region"]==region}
    choices = product(options(cuts[low],False), options(cuts[high],False))
    rates = [F(x-u,x-u+y-v) for (x,y),(u,v) in choices if x>=u and y>=v and x+y>u+v]
    return min(rates),max(rates)
