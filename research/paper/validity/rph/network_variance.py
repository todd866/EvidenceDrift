"""Digitise the two adjacent complication rows and the screw-accuracy contrast."""
from screw_counts import MIS, OPEN, patterns, rank_test
from urllib.request import urlopen
from hashlib import sha256
from io import BytesIO
from PIL import Image
import numpy as np
from math import exp, log, sqrt
from scipy.optimize import minimize_scalar

URL = "https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs12891-025-08700-1/MediaObjects/12891_2025_8700_Fig5_HTML.png"
DIGEST = "34f782e9167e85bb6ccad436bcf5add4a552002c3a09f7ce8740cf09ef425a88"


def figure():
    data = urlopen(URL, timeout=25).read()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("source image changed, check row locations")
    return np.asarray(Image.open(BytesIO(data)).convert("RGB"),dtype=int)


def read_bar(image, panel, y, red=False):
    start, end, zero, scale = {"E":(730,1370,1030,59.1), "F":(1435,2000,1992,138.5)}[panel]
    r,g,b = image[y-3:y+4,start:end].T
    if red:
        b,r = r,b
    count = ((b-r>65)&(b-g>65)).sum(axis=1)
    xx = np.flatnonzero(count) + start
    peak = np.flatnonzero(count==max(count)) + start
    if not len(xx) or np.any(np.diff(xx) != 1):
        raise ValueError("ambiguous interval")
    return int(min(xx)), float(np.mean(peak)), int(max(xx))


def table_bar(a, n, b, m):
    cells = [a, n-a, b, m-b]
    if min(cells) == 0:
        cells = [c+.5 for c in cells]
    x,y,z,w = cells
    center = log(x*w/(y*z))
    width = 1.96*sqrt(sum(1/c for c in cells))
    return np.array([center-width,center,center+width])


def recover(bar, n, m, zero=1030, scale=59.1):
    # Conditional on arm sizes, numerator orientation, Wald and zero correction.
    return [(i,j) for i in range(n+1) for j in range(m+1)
            if max(abs(zero+scale*table_bar(i,n,j,m)-bar)) <= 1]


def fixed(bars):
    points = [(x-1030)/59.1 for _,x,_ in bars]
    weights = [(2*1.96*59.1/(r-l))**2 for l,_,r in bars]
    center = np.average(points, weights=weights)
    half = 1.96/sqrt(sum(weights))
    return [round(exp(v),4) for v in (center-half,center,center+half)]


def cluster(arm, hist):
    # Within each stratum both sum(y) and m are fixed, so only sum(y²) varies.
    total = sum(m*n for m,n,k in arm)
    events = sum(k for m,n,k in arm)
    p = events/total
    n = sum(count for m,count,k in arm)
    residual = sum(y*y for y in hist) + sum(
        count*(m*p)**2 - 2*m*p*k for m,count,k in arm)
    return n/(n-1)*residual/(events*(1-p))**2


def limits(correction):
    x, y = patterns(MIS,20), patterns(OPEN,16)
    p = rank_test(x,y,correction)
    i,j = np.where((p >= .0945) & (p < .0955))
    vx = np.array([cluster(MIS,v) for v in x])
    vy = np.array([cluster(OPEN,v) for v in y])
    variance = vx[i]+vy[j]
    theta = log(37*209/(449*41))
    return theta, variance


def audit(im):
    rows = [read_bar(im, "E", y) for y in (748,762,776,790,805,819,834,848,863)]
    print("E19/E20", rows[6:8], recover(rows[6],21,26), recover(rows[7],27,48))
    print("E direct", fixed(rows), "excluding both", fixed(rows[:6]+rows[8:]),
          "red", read_bar(im, "E", 892, True))
    blue = read_bar(im, "F", 823)
    red = read_bar(im, "F", 844, True)
    predicted = 1992+138.5*table_bar(37,486,41,250)
    if max(abs(predicted-blue)) > 1:
        raise ValueError("screw comparison failed")
    print("F", blue, red, predicted)
    independent = sum(1/k for k in [37,449,41,209])
    for correction in (0,1):
        theta, v = limits(correction)
        print("direct", correction, len(v), float(min(v)), float(max(v)),
              int(sum(theta+1.96*np.sqrt(v)>=0)))
        for error in (-1,0,1):
            half = ((red[2]-red[0])/2+error)/138.5
            extra = (half/1.96)**2-independent
            print("retained", error, round(extra,6),
                  round(exp(theta+1.96*sqrt(min(v)+extra)),5),
                  round(exp(theta+1.96*sqrt(max(v)+extra)),5))


# One independent mean per edge of the star. Common between-study variance.
def estimates(group):
    y = np.array([(m-1992)/138.5 for l,m,r in group])
    v = np.array([((r-l)/(2*138.5*1.96))**2 for l,m,r in group])
    return y, v


def reml(groups):
    data = [estimates(g) for g in groups if len(g) > 1]
    if not data:
        raise ValueError("no residual information")
    def objective(tau2):
        value = 0.
        for y,v in data:
            w = 1/(v+tau2)
            value += np.log(v+tau2).sum()+log(w.sum())
            value += np.sum(w*(y-np.average(y,weights=w))**2)
        return value
    # At this upper limit all weights are small. Check for a boundary fit.
    fit = minimize_scalar(objective, bounds=(0,10), method="bounded")
    if not fit.success or fit.x > 9.999:
        raise ValueError("check profile range")
    return 0. if objective(0) <= fit.fun else float(fit.x)


def pooled(group, tau2):
    y, v = estimates(group)
    w = 1/(v+tau2)
    center = np.average(y, weights=w)
    half = 1.96/sqrt(w.sum())
    return 1992 + 138.5*np.array([center-half,center,center+half])


def refit(im):
    groups = [[read_bar(im,"F",y) for y in ys]
              for ys in [(657,678,699),(823,),(948,966)]]
    tau2 = reml(groups)
    print("star REML", tau2)
    for g,y in zip(groups,(719,844,986)):
        red = read_bar(im,"F",y,True)
        predicted = pooled(g,tau2)
        print(red, predicted)
        if max(abs(predicted-red)) > 2:
            raise ValueError("check model against plotted results")
    for correction in (0,1):
        theta,v = limits(correction)
        print("refit upper OR", correction, *(round(exp(theta+1.96*sqrt(x+tau2)),5)
                                              for x in (min(v),max(v))))


if __name__ == "__main__":
    image = figure()
    audit(image)
    refit(image)
