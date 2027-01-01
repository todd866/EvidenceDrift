"""Sensitivity of paired contact fractions. Only aggregates leave the process."""
from collections import Counter
from math import comb
from fractions import Fraction
from statistics import mean
import sys
from pancontact import load, match, split


def reference(values):
    # Uniformly assign the fixed contact labels to acts within each pair.
    freq = Counter({0:1})
    observed = 0
    expected = 0
    size = 1
    for f,m,a,b in values:
        k = a+b
        observed += a
        expected += Fraction(f*k,f+m)
        size *= comb(f+m,k)
        new = Counter()
        for i in range(max(0,k-m), min(f,k)+1):
            ways = comb(f,i)*comb(m,k-i)
            for x,n in freq.items():
                new[x+i] += ways*n
        freq = new
    assert sum(freq.values())==size
    tail = sum(n for x,n in freq.items() if abs(x-expected)>=abs(observed-expected))
    return observed,float(expected),tail/size


def statistics(values):
    F,M,A,B,raw,common,_ = split(values)
    d = [a/f-b/m for f,m,a,b in values]
    h = [f*m/(f+m) for f,m,a,b in values]
    return raw,common,mean(d),sum(x*y for x,y in zip(d,h))/sum(h)


def records(rows):
    by = {(r[9],r[11],r[10]):r for r in rows}
    pairs = []
    for (g,i,j),r in by.items():
        if r[5]=="F" and r[4]=="M":
            s = by[g,j,i]
            if r[6] and s[6]:
                pairs.append((i,j,(r[6],s[6],r[7],s[7])))
    assert [v for i,j,v in pairs]==[v[1:] for v in match(rows) if v[1] and v[2]]
    return pairs


def report(path):
    data = load(path)
    for age in [0,12]:
        for sp in ("bonobo","chimp"):
            pairs = records([r for r in data if r[0]==sp and min(r[2:4])>age])
            values = [v for i,j,v in pairs]
            animals = {u for i,j,v in pairs for u in (i,j)}
            print(sp,"age >",age,"animals",len(animals))
            print("minimum acts each way, pairs, raw, common, equal, harmonic (pp)")
            for t in (1,2,3,5):
                keep = [v for v in values if min(v[:2])>=t]
                print(t,len(keep),*(f"{100*x:.3f}" for x in statistics(keep)))
            omits = [statistics([v for i,j,v in pairs if u not in (i,j)]) for u in animals]
            for label,v in zip(("raw","common","equal","harmonic"),zip(*omits)):
                print(label,"omit animal min max pp, positive",f"{100*min(v):.3f}",
                      f"{100*max(v):.3f}",sum(x>0 for x in v))
            obs,exp,tail = reference(values)
            print("female contacts actual, expected, absolute tail",obs,f"{exp:.3f}",f"{tail:.5f}")


if __name__=="__main__":
    report(sys.argv[1])
