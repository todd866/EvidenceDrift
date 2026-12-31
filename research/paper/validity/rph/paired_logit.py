"""Audit additive Bernoulli fits over a finite set of compatible tables."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import csv
import sys

import numpy as np
from scipy.optimize import root
from scipy.special import expit
from paired import margins, completions


def design(strata):
    k=len(strata)
    X=np.column_stack([np.repeat(np.eye(k),2,axis=0),np.tile([1,0],k)])
    sizes=np.array([m for n,h,u in strata for m in (h,n-h)])
    return X,sizes


def events(strata,cells):
    return tuple(z for (_,_,u),a in zip(strata,cells,strict=True) for z in (a,u-a))


def fit(X,n,y):
    suff=X.T@y
    def score(beta):
        return suff-X.T@(n*expit(X@beta))
    sol=root(score,np.zeros(X.shape[1]),tol=1e-11)
    if not sol.success or np.max(np.abs(score(sol.x)))>1e-7:
        raise ValueError('no verified root')
    return sol.x


def mass(n,y):
    result=1
    for size,count in zip(n,y,strict=True):
        result*=comb(int(size),int(count))
    return result


def exact_tails(weights):
    # Equal or smaller conditional mass, ties included. Integer comparisons.
    if not weights or min(weights)<=0:
        raise ValueError('positive multiplicities required')
    total=sum(weights)
    return [F(sum(w for w in weights if w<=v),total) for v in weights]


def auc(scores,n,y):
    neg=n-y
    ranks=np.sign(scores[:,None]-scores[None,:])
    return float(y@(1+ranks)@neg/(2*y.sum()*neg.sum()))


def audit(strata,target):
    X,n=design(strata)
    rows=[r[:len(strata)] for r in completions(strata,target)]
    ys=[np.array(events(strata,r)) for r in rows]
    tails=exact_tails([mass(n,y) for y in ys])
    beta=fit(X,n,ys[0])
    eta=X@beta
    prob=expit(eta)
    if len(set(eta))!=len(eta):
        raise ValueError('check score ties')
    for r,y,p in zip(rows,ys,tails):
        if not np.array_equal(X.T@y,X.T@ys[0]):
            raise ValueError('different sufficient statistics')
        # Refitting is redundant but exercises the numerical path.
        if not np.allclose(beta,fit(X,n,y),rtol=0,atol=1e-9):
            raise ValueError('fit changed')
        loss=(n@np.logaddexp(0,eta)-y@eta)/n.sum()
        err=max(abs(y/n-prob))
        pred=eta>=0
        correct=int(y@pred+(n-y)@(~pred))
        yield (*r,round(float(np.exp(beta[-1])),8),round(float(loss),10),
               round(auc(eta,n,y),8),correct,round(float(err),8),float(p),int(p<=F(1,20)))


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('unlikely likely certain history_OR log_loss auc correct max_cell_error conditional_p rejects'.split())
    out.writerows(audit(*margins(Path(sys.argv[1]))))
