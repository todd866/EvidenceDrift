"""Rim point versus globe. Published aggregate inputs from PMID 21242432."""
import json
import re
import subprocess
from math import sqrt, inf
from statistics import mean, stdev
from itertools import product
from scipy.optimize import linear_sum_assignment

# orbit count, sagittal mean and sample SD, radial mean and sample SD in mm
SERIES = [(15, 4.6, 4.2, 3.7, 2.1), (12, 5.0, 4.5, 2.1, 1.2)]


LOWER = [(15, 12.6, 3.7, 6.6, 2.2), (12, 11.1, 4.3, 6.5, 1.9)]


def check_source():
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
           "query=EXT_ID:21242432%20AND%20SRC:MED&resultType=core&format=json")
    raw = subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "60", url])
    paper = json.loads(raw)["resultList"]["result"][0]
    assert paper["doi"] == "10.1001/archfacial.2010.102"
    abstract = re.sub("<[^>]+>", "", paper["abstractText"])
    nums = [float(x) for x in re.findall(r"\d+\.\d+", abstract)]
    assert len(nums) == 32
    assert "15 " in abstract and "12 " in abstract
    for j in range(2):
        v = nums[16*j:16*(j+1)]
        assert v[:2]+v[8:10] == list(SERIES[j][1:])
        assert v[4:6]+v[12:14] == list(LOWER[j][1:])


def threshold(gap, h, r, eye=12):
    """Greatest signed depth for the point to arrive no later than the eye."""
    z = eye + gap - h
    if abs(z) > r:
        return -inf
    return eye + sqrt(r*r-z*z) - sqrt((r+eye)**2-h*h)


def switches(depth, gap, h, r, shift, eye=12):
    t = threshold(gap, h, r, eye)
    return int(depth-shift < t < depth)


def spread(n, mu, sd, power):
    v = [i**power for i in range(n)]
    m, s = mean(v), stdev(v)
    out = [mu+sd*(x-m)/s for x in v]
    assert abs(mean(out)-mu) < 1e-10 and abs(stdev(out)-sd) < 1e-10
    return out


def extrema(a):
    limits = []
    for maximize in (False, True):
        i, j = linear_sum_assignment(a, maximize=maximize)
        assert len(set(i)) == len(set(j)) == len(a)
        limits.append(sum(a[x][y] for x,y in zip(i,j)))
    return tuple(limits)


def bounds(d, g, aims, r, shift, eye):
    a = [[sum(switches(x, y, h, r, shift, eye) for h in aims)
          for y in g] for x in d]
    return extrema(a)


def run():
    aims = (0, 4, 8, 12, 16, 20)
    results = {}
    for idx, (n, dm, ds, gm, gs) in enumerate(SERIES + LOWER):
        upper = idx < len(SERIES)
        print("upper" if upper else "lower")
        print("orbits", n, "mean geometry, radius, depth thresholds at", *aims)
        for r in (20, 35, 60):
            print(r, *(round(threshold(gm,h,r), 3) for h in aims))
        for power in (1, 2):
            d = spread(n,dm,ds,power)
            g = spread(n,gm,gs,power)
            assert min(g) >= 0
            print("power",power,"ranges depth gap",*(round(x,3) for x in (min(d),max(d),min(g),max(g))))
            print("aim min max switched, probe 35 shift 4 eye 12")
            for h in aims:
                print(h,*bounds(d,g,[h],35,4,12))
            print("probe shift eye common pairing min max, separate pairings min max, mean geometry count /6")
            for r, shift, eye in product((20,35,60),(2,4,6),(11,12,13)):
                fixed = bounds(d,g,aims,r,shift,eye)
                free = tuple(map(sum,zip(*(bounds(d,g,[h],r,shift,eye) for h in aims))))
                assert free[0] <= fixed[0] <= fixed[1] <= free[1]
                plug = sum(switches(dm,gm,h,r,shift,eye) for h in aims)
                print(r,shift,eye,*fixed,*free,plug)
                results[n,upper,power,r,shift,eye] = fixed
                if not upper:
                    top = results[n,True,power,r,shift,eye]
                    if top[0] <= fixed[1]:
                        print("no strict upper lead",n,power,r,shift,eye,*top,*fixed)
    for n in (15, 12):
        comparisons = [(v,results[n,False,p,r,s,e])
                       for (size,upper,p,r,s,e),v in results.items()
                       if n == size and upper]
        print(n,"upper minimum exceeds lower maximum",
              sum(a[0]>b[1] for a,b in comparisons),"of",len(comparisons))
        print("lower minimum exceeds upper maximum",sum(b[0]>a[1] for a,b in comparisons))


if __name__ == "__main__":
    check_source()
    run()
