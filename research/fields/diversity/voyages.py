"""Aggregate ancestry-sharing matrices only. Units are multiples of random sharing."""
import sys
from itertools import product, combinations
import pymupdf as pdf
import numpy as np
from scipy.optimize import linprog

NAMES = "Papuan CHB CHS JPT CDX KHV CEU GBR IBS TSI FIN GIH PJL BEB ITU STU".split()


def read(path):
    with pdf.open(path) as d:
        for page,kind in [(170,"Denisovan"),(171,"Neanderthal")]:
            words = d[page-1].get_text().split()
            assert kind+"-like" in words
            start = words.index("Papuan")
            assert words[start:start+16] == NAMES
            rows = np.array(words[start+16:]).reshape(16,17)
            assert list(rows[:,0]) == NAMES
            g = rows[:,1:].astype(float)
            assert np.array_equal(g,g.T)
            yield kind,g


def ceiling(g,target,refs,eps=.005):
    # For any nonnegative remainder, sharing with each reference must cover
    # the contribution from every copied profile. Relax printed rounding outward.
    block = g[np.ix_(refs,refs)]-eps
    obs = g[target,refs]+eps
    n = len(refs)
    fit = linprog(-np.ones(n),A_ub=block,b_ub=obs,bounds=(0,None))
    assert fit.success
    dual = -fit.ineqlin.marginals
    assert min(dual)>=-1e-8 and min(block.T@dual)>=1-1e-8
    assert abs(obs@dual + fit.fun)<1e-7
    return -fit.fun,dual


def split_checks(g):
    # No row provides both a source profile and a measuring population.
    groups = [range(i,i+5) for i in (1,6,11)]
    for pairs in product(*(combinations(group,2) for group in groups)):
        donors = [i for pair in pairs for i in pair]
        probes = [i for i in range(1,16) if i not in donors]
        means = g[:,probes].mean(axis=1)
        yield (means[0]+.005)/(min(means[donors])-.005)


def certificate(g,d):
    # Integer thousandths after a half-last-digit relaxation.
    x = np.ceil(d*10**7).astype(np.int64)
    a = np.rint(g[1:,1:]*1000).astype(np.int64)-5
    b = np.rint(g[0,1:]*1000).astype(np.int64)+5
    assert min(x)>=0 and min(a@x)>=10**10
    return int(b@x),int(min(a@x)),[(k,int(v)) for k,v in zip(NAMES[1:],x) if v]


def report(g):
    refs = list(range(1,16))
    print("Papuan mean, smallest donor mean",round(float(g[0,1:].mean()),6),round(float(min(g[1:,1:].mean(axis=1))),6))
    print("regional means",*(round(float(x.mean()),3) for x in np.split(g[0,1:],3)))
    for eps in (0,.005):
        top,d = ceiling(g,0,refs,eps)
        print("slack",eps,"ceiling",round(min(1,float(top)),6))
    print("integer witness target, minimum, weights",certificate(g,d))
    splits = list(split_checks(g))
    print("split count, min, max",len(splits),round(min(splits),6),round(max(splits),6))
    for j in (1,6,11):
        reduced = [i for i in refs if not j<=i<j+5]
        print("without",NAMES[j],round(ceiling(g,0,reduced)[0],6))
    print("holdouts among the 15 (Papuan excluded throughout)")
    for i in refs:
        print(NAMES[i],round(min(1,ceiling(g,i,[j for j in refs if j!=i])[0]),6))


if __name__ == "__main__":
    for kind,g in read(sys.argv[1]):
        print(kind)
        report(g)
