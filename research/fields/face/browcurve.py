"""Reconcile Table 8 with the vector paths in Figures 67 and 68."""
from math import exp, log
from fractions import Fraction
import sys
from itertools import combinations_with_replacement
import pymupdf
from browpeak import read


def fit(events,censors):
    # Profile out the inverse scale in 1-exp(-(lambda*x)^shape).
    logs = [log(x) for x in events+censors]
    avg = sum(map(log,events))/len(events)
    lo,hi = .01,20.
    for _ in range(80):
        k = (lo+hi)/2
        w = [exp(k*t) for t in logs]
        if 1/k+avg>sum(a*b for a,b in zip(w,logs))/sum(w):
            lo = k
        else:
            hi = k
    return k,(len(events)/sum(w))**(1/k)


def km(events,censors):
    survival = Fraction(1)
    out = []
    for i,x in enumerate(sorted(events)):
        risk = len(events)-i+sum(t>=x for t in censors)
        survival *= Fraction(risk-1,risk)
        out.append(1-survival)
    return out


def chart(page):
    paths = page.get_drawings()
    top,right,bottom,left = [x['rect'] for x in paths[:4]]
    def force(x):
        return 4000*(x-left.x0)/(right.x0-left.x0)
    def prob(y):
        return (bottom.y0-y)/(bottom.y0-top.y0)
    jumps,knots,smooth = [],[],[]
    for path in paths:
        r = path['rect']
        if not path['width']:
            continue
        if .94<path['width']<.96:
            if r.width<.01 and 4<r.height<15 and r.y1<=bottom.y1+.01:
                jumps.append((force(r.x0),prob(r.y0)))
            if r.height<.01 and r.width>1 and 0<prob(r.y0)<1:
                knots.append((force(r.x1),prob(r.y0)))
        if 1.42<path['width']<1.43 and 7<r.width<10 and r.x1<=right.x0+.01:
            smooth.append((force(r.x1),prob(r.y0)))
    if len(jumps)!=22 or len(smooth)!=40:
        raise ValueError((len(jumps),len(smooth)))
    extra = [round(x) for x,y in knots if 890<x<4000 and
             min(abs(y-v) for _,v in jumps)<.001 and
             min(abs(x-t) for t,_ in jumps)>6]
    return jumps,smooth,extra


def err(points,k,lam):
    return 100*max(abs(y-1+exp(-(lam*x)**k)) for x,y in points)


def report(path):
    events = sorted(r[2] for r in read(path) if len(r)==3)
    with pymupdf.open(path) as pdf:
        for i,printed in [(113,(1.79,.00033)),(114,(2.83,.00044))]:
            jumps,line,extra = chart(pdf[i])
            print("figure",i-46,"steps",len(jumps),"extra flat knots",extra)
            print("max force residual N",round(max(abs(x-t) for (x,_),t in zip(jumps,events)),3))
            high = [5236,5402,5934,7613]
            if i==113:
                # A censor in slot j falls after j events, before event j+1.
                positions = [t-1 for t in events]+[events[-1]+1]
                fits = []
                for a,b in combinations_with_replacement(range(23),2):
                    risks = km(events,high+[positions[a],positions[b]])
                    fits.append((100*max(abs(y-v) for (_,y),v in zip(jumps,risks)),a,b))
                print("slot pairs",len(fits),"best two (max pp, slots)",
                      [(round(e,4),a,b) for e,a,b in sorted(fits)[:2]])
            cases = [('events only',[])] if i==114 else [
                ('high only',high),('plus 2266',high+[2266]),
                ('plus both',high+[2266,extra[1]]),
                ('lower bracket',high+[2266,2727]),
                ('upper bracket',high+[2266,3117])]
            for label,c in cases:
                risks = km(events,c)
                med = min(t for t,v in zip(events,risks) if v>=Fraction(1,2))
                e = max(abs(y-v) for (_,y),v in zip(jumps,risks))
                k,lam = fit(events,c)
                print(label,'KM median, final %, max pp, shape, lambda, smooth max pp',
                      med,round(float(risks[-1])*100,3),round(e*100,3),
                      round(k,6),round(lam,9),round(err(line,k,lam),3))
            print("printed smooth max pp",round(err(line,*printed),3))
            x,y = line[-1]
            print("right edge N and plotted %",round(x),round(100*y,3))
            k,lam = printed
            print("right edge % under printed rounding corners",
                  [round(100*(1-exp(-((lam+b)*x)**(k+a))),3)
                   for a in [-.005,.005] for b in [-.000005,.000005]])


if __name__ == "__main__":
    report(sys.argv[1])
