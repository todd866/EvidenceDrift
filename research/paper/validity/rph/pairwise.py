"""Exact reconstruction bounds for three binary variables from their pairwise tables."""
from fractions import Fraction
from xml.etree import ElementTree as ET
import sys


def feasible(sizes, total, first, second):
    """Group order 00,10,01,11. Counts refer to the third variable being positive."""
    if len(sizes)!=4 or any(type(x) is not int or x<0 for x in (*sizes,total,first,second)):
        raise ValueError("expected nonnegative integers and four joint group sizes")
    a,b,c,d = sizes
    offset = total-first-second
    lo = max(0,-offset,first-b,second-c)
    hi = min(d,a-offset,first,second)
    if hi<lo:
        raise ValueError("inconsistent pairwise tables")
    return tuple((offset+x,first-x,second-x,x) for x in (lo,hi))


def audit(sizes,cells):
    if any(type(x) is not int or not 0<=x<=n for x,n in zip(cells,sizes,strict=True)):
        raise ValueError("observed cells outside group totals")
    a,b,c,d = cells
    left,right = feasible(sizes,sum(cells),b+d,c+d)
    def diff(v):
        return Fraction(v[2],sizes[2])-Fraction(v[0],sizes[0])
    if not sizes[0] or not sizes[2]:
        raise ValueError("undefined conditional contrast")
    return right[3]-left[3]+1,diff(right),diff(cells),diff(left)


def giog(path):
    table = next(ET.parse(path).iter("table-wrap"))
    rows = [[" ".join("".join(c.itertext()).split()) for c in r] for r in table.iter("tr")]
    sizes = tuple(int(v.split("N = ")[1].split()[0]) for v in rows[0][1:5])
    # Standalone binary rows. Multi-category destinations and housing have missing totals.
    for row in rows[1:]:
        if row[0].startswith(("Female sex","Dementia","Extracapsular","Time-to-surgery",
                              "In-hospital complications","CAS")):
            yield row[0],audit(sizes,tuple(int(v.split()[0]) for v in row[1:5]))


if __name__=="__main__":
    for name,(count,lo,obs,hi) in giog(sys.argv[1]):
        print(name,count,*(round(100*float(x),2) for x in (lo,obs,hi)))
