"""Compare rank summaries with direct and indirect intervals from Figure 5."""
from itertools import permutations, combinations
from scipy.optimize import linprog
from network_variance import figure
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import re
from math import hypot
from scipy.special import ndtr
import numpy as np

# crop left/right, null x, pixels per unit, red row centres, reported SUCRA
PANELS = {
    "A": (56,625,111.5,3.195, (153,350,443), (6.2,69.3,94.5,30.0)),
    "B": (728,1358,795.8,.554, (146,349,444), (13.6,62.6,100.,23.8)),
    "C": (1428,1998,1581.5,131.1, (270,438), (8.8,89.8,51.4)),
    "D": (57,627,135.,11.25,(837,993), (18.2,97.1,34.6)),
    "E": (730,1370,1030.,59.1,(675,892,993), (9.9,78.9,60.,51.2)),
    "F": (1435,2000,1992.,138.5,(719,844,989), (99.4,15.9,59.8,25.)),
}


def bar(im, left, right, y):
    r,g,b = im[y-4:y+5,left:right].T
    count = ((r-g > 65) & (r-b > 65)).sum(axis=1)
    xx = np.flatnonzero(count) + left
    peak = np.flatnonzero(count == max(count)) + left
    if not len(xx) or np.any(np.diff(xx) != 1):
        raise ValueError(f"broken row {y}")
    return int(min(xx)), float(np.mean(peak)), int(max(xx))


def estimates(im, panel):
    left,right,null,scale,ys,reported = PANELS[panel]
    bars = [bar(im,left,right,y) for y in ys]
    means = [0]+[(m-null)/scale for l,m,r in bars]
    errors = [0]+[(r-l)/(2*1.96*scale) for l,m,r in bars]
    return bars,means,errors


def ranks(means, errors):
    return [100*np.mean([ndtr((a-b)/hypot(s,t))
                         for j,(b,t) in enumerate(zip(means,errors)) if i != j])
            for i,(a,s) in enumerate(zip(means,errors))]


def rank_limits(scores, i, j, rounding=.05):
    """Sharp range over strict ranking mixtures. Scores and rounding in percent."""
    k = len(scores)
    if not (2 <= k <= 7 and 0 <= i < k and 0 <= j < k and i != j and rounding >= 0):
        raise ValueError("invalid contrast or size")
    orders = np.array(list(permutations(range(k))))
    # Columns represent permutations of the number beaten by each treatment.
    s = 100*orders.T/(k-1)
    target = np.asarray(scores)
    win = (orders[:,i] > orders[:,j]).astype(float)
    bounds = []
    for sign in (1,-1):
        result = linprog(sign*win, A_ub=np.vstack([s,-s]),
                         b_ub=np.r_[target+rounding, -target+rounding],
                         A_eq=np.ones((1,len(win))), b_eq=[1], method="highs")
        if not result.success:
            raise ValueError("no certified ranking distribution: "+result.message)
        bounds.append(float(win @ result.x))
    return tuple(bounds)


def contrast(means, errors, i, j):
    d = means[i]-means[j]
    half = 1.96*hypot(errors[i],errors[j])
    return d, d-half, d+half, float(2*ndtr(-1.96*abs(d)/half))


def audit(im):
    rows = []
    for panel, spec in PANELS.items():
        bars,m,s = estimates(im,panel)
        labels = "TDPR" if len(m)==4 else "TPR"
        # F plots open accuracy relative to the alternative. Low ranks favour accuracy.
        scores = np.array(spec[-1])
        if panel == "F":
            scores = 100-scores
            m = [-x for x in m]
        print(panel,labels,"max rank error (pp)",round(max(abs(scores-ranks(m,s))),3))
        for i,j in combinations(range(len(m)),2):
            if m[i] < m[j]:
                i,j = j,i
            bounds = rank_limits(scores,i,j)
            result = contrast(m,s,i,j)
            rows.append((panel,labels[i]+labels[j],*result,*bounds))
    return rows


def verify_source():
    url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC12044753.1/PMC12044753.1.xml"
    with urlopen(url, timeout=25) as r:
        root = ET.fromstring(r.read())
    paragraphs = [" ".join("".join(p.itertext()).split()) for p in root.findall(".//body//p")]
    for key, tag in zip(PANELS, ["highest Constant-Murley", "SUCRA: 100.0%", "SUCRA: 89.8%",
                                 "SUCRA: 97.1%", "SUCRA: 78.9%", "SUCRA: 15.9%"]):
        row, = [s for s in paragraphs if tag in s]
        if sorted(map(float,re.findall(r"(\d+\.\d+)%",row))) != sorted(PANELS[key][-1]):
            raise ValueError(f"rank values changed in panel {key}")
    for phrase in ("significantly shorter operative time compared to traditional, 3D-printing, and robot-assisted fixation",
                   "no significant difference between conventional and robot-assisted treatments"):
        if not any(phrase in s for s in paragraphs):
            raise ValueError("review wording changed")


if __name__ == "__main__":
    verify_source()
    contrasts = audit(figure())
    for panel,pair,*numbers in contrasts:
        print(panel,pair,*[float(f"{x:.5g}") for x in numbers])
