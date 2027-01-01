"""Read vector heights in Hooper et al. (2015), figures 7 and 8."""
from hashlib import sha256
from pathlib import Path
from itertools import combinations_with_replacement
import sys
import pymupdf

PIN = "4642297481e11e9d420869904b7f38672c5455e3c309035fae46df12b1a32978"
SIZES = [2,3,4,6,8] + list(range(1,9)) + [1,2,3,4,5,6,8]


def read(file):
    data = Path(file).read_bytes()
    assert sha256(data).hexdigest() == PIN
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        paths = doc[7].get_drawings()
    bars = {}
    sales = {}
    for d in paths:
        r = d["rect"]
        if not d["fill"]:
            continue
        if 10 < r.width < 13 and r.y0 < 240:
            bars.setdefault(round(r.x0,1), {})[round(d["fill"][0],2)] = r.height
        if 2 < r.width < 6 and abs(r.y1-419.92)<.02 and d["fill"][0]==1:
            sales[round(r.x0,1)] = r.height
    assert len(bars)==20
    groups = []
    for x in sorted(bars):
        h = [bars[x][c] for c in (.41,.75,.43,.79)]
        assert abs(sum(h)-153.392)<.01
        groups.append([a/sum(h) for a in h])
    return groups, sales


def fits(parts, n, tol):
    counts = tuple(round(n*p) for p in parts)
    if sum(counts)==n and all(abs(c/n-p)<=tol for c,p in zip(counts,parts)):
        return counts


def minimum(groups, tol):
    return [next((k for k in range(1,110) if fits(p,k*s,tol)),110)
            for s,p in zip(SIZES,groups)]


def crews():
    # Adult totals per trip. One of the fifteen adults is a woman.
    for a in combinations_with_replacement(range(6),6):
        if sum(a)==15:
            for w in set(a)-{0}:
                men = list(a)
                men[men.index(w)] -= 1
                yield sum(0<x<5 for x in a), men.count(5)


def bound(total, five, k, error=.01):
    return 1-k*(five-error)/(6*(total+error))


def main(path):
    groups, sales = read(path)
    print("minimum trips by bar, giant / western / stingless, then sum")
    for tol in (.0001,.001,.005,.01):
        m = minimum(groups,tol)
        print(tol,m[:5],m[5:13],m[13:],sum(m))
    print("western size 5 possibilities (adult men, boys, adult women, girls)")
    for k in range(1,9):
        if row := fits(groups[9],5*k,.005):
            print(k,row)
    print("western sales heights in points, sizes 5-8 then five adult men")
    print([round(sales[x],3) for x in (121,131.5,142,152.5,376.5)])
    print("possible mixed trip counts by number of all-men crews")
    for n in range(3):
        print(n, sorted({x for x,y in crews() if y==n}))
    print("upper share outside all-men five-person crews, by five-men denominator")
    for k in range(1,5):
        print(k,round(bound(sales[121],sales[376.5],k),6))
    print("member appearances with 109 trips and mean rounding to 3.0")
    print([n for n in range(109,873) if 295*109<=100*n<305*109])




def layouts(groups, tol):
    # (trips, large stinging, people, sum of squared sizes) -> one witness
    options = [[k for k in range(1,110) if fits(p,s*k,tol)]
               for s,p in zip(SIZES,groups)]
    if not all(options):
        return {}
    low = sum(v[0] for v in options)
    states = {(0,0,0,0): ()}
    for i,(s,opts) in enumerate(zip(SIZES, options)):
        low -= opts[0]
        nxt = {}
        for (t,l,n,q),counts in states.items():
            for k in opts:
                if t+k+low>109:
                    break
                big = l+k*(i<13 and s>=5)
                if big<=13 and n+k*s<=332:
                    nxt[t+k,big,n+k*s,q+k*s*s] = counts+(k,)
        states = nxt
    return {key:v for key,v in states.items() for t,l,n,q in [key]
            if t==109 and l==13 and 322<=n<=332 and
            175**2*109*108 <= 10000*(109*q-n*n) < 185**2*109*108}


if __name__=="__main__":
    main(sys.argv[1])
    groups,_ = read(sys.argv[1])
    for tol in (.005,.01):
        possible = layouts(groups,tol)
        print("tolerance, feasible moment pairs, first example",tol,len(possible),
              next(iter(possible.items()),None))
