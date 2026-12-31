"""Possible ordinal GEE sensitivity, independent cycles within working covariance."""
from functools import lru_cache
from math import sqrt,erfc
import numpy as np
from scipy.special import expit
from scipy.optimize import root
from ivf_joint import A,B,build,search
import csv,sys

GRADES='.mts'
COUNTS=np.array([[432,18,0,6],[418,40,11,5]])


def components(beta,indicator_independence):
    scores=[]
    bread=np.zeros((4,4))
    for arm,counts in enumerate(COUNTS):
        design=np.column_stack((np.eye(3),np.full(3,arm)))
        p=expit(design@beta)
        deriv=(p*(1-p))[:,None]*design
        v=np.minimum.outer(p,p)-np.outer(p,p)
        if indicator_independence:
            v=np.diag(np.diag(v))
        coef=np.linalg.solve(v,deriv)
        residual=(np.arange(4)[:,None]>np.arange(3))-p
        scores.append(residual@coef)
        bread+=counts.sum()*deriv.T@coef
    return np.array(scores),bread


def fit(indicator_independence):
    def equations(b):
        return (COUNTS[:,:,None]*components(b,indicator_independence)[0]).sum(axis=(0,1))
    result=root(equations,[-3,-4,-5,1],tol=1e-11)
    if not result.success or max(abs(equations(result.x)))>1e-7:
        raise ValueError('nonconvergence')
    scores,bread=components(result.x,indicator_independence)
    return result.x[-1],scores@np.linalg.inv(bread)[:,-1]


def evaluator(indicator_independence):
    beta,weights=fit(indicator_independence)

    @lru_cache(None)
    def meat(arm,key):
        h=build((A,B)[arm],key)
        return sum(num*sum(weights[arm,GRADES.index(c)] for c in row if c!='?')**2
                   for row,num in h.items())
    return lambda a,b:erfc(abs(beta)/sqrt(2*(meat(0,a)+meat(1,b))))


def report():
    from collections import defaultdict
    groups=defaultdict(list)
    models=[evaluator(False),evaluator(True)]
    for a,b,x,y,pm,pa in search():
        scores=[model(a,b) for model in models]
        groups[x,y].append([int(.0005<=p<.0015) for p in scores]+
                           [int(abs(pa-.001)<.00005 and abs(pm-.008)<.00005)])
    for (x,y),flags in sorted(groups.items()):
        yield [x,y,len(flags),*map(sum,zip(*flags)),sum(i*k for i,j,k in flags),
               sum(i*j*k for i,j,k in flags)]


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('reduced standard binary ordinal_block ordinal_diagonal inner_binary block_inner both_inner'.split())
    w.writerows(report())
