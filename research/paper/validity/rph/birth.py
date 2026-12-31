"""Independent aggregate live-birth reconstruction. See birth.md for assumptions."""
from itertools import permutations, product
from fertility import panels, fetch, REVIEW, recover, trial_counts, TRIAL
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.linalg import block_diag

# Each trial has a common IM arm. Labels follow Figure 3 in fertility.py.
NAMES = ("IM", "IM+hCG", "IM+VS", "DYD", "VG", "VS")
def trials(combo):
    return {
        22: [(0,70,121),(1,69,124)],
        33: [(0,186,421),(2,combo,408),(5,63,231)],
        36: [(0,19,44),(3,21,52),(4,21,55)],
        37: [(0,18,60),(3,17,60),(5,16,60)],
        44: [(0,230,726),(4,235,721)]}


def system(data):
    design, effects, cov, extra = [],[],[],[]
    for group in data.values():
        ids, counts, totals = np.array(group).T
        odds = np.log(counts/(totals-counts))
        variance = 1/counts+1/(totals-counts)
        design.extend(np.eye(6)[ids[1:],1:]-np.eye(6)[ids[0],1:])
        effects.extend(odds[1:]-odds[0])
        cov.append(np.diag(variance[1:])+variance[0])
        extra.append((np.eye(len(group)-1)+1)/2)
    return np.array(design), np.array(effects), block_diag(*cov), block_diag(*extra)


def fit(data, tau2=None):
    X,y,S,H = system(data)
    active = X.any(axis=0)
    X = X[:,active]
    if tau2 == "DL":
        W = np.linalg.inv(S)
        P = W-W@X@np.linalg.solve(X.T@W@X,X.T@W)
        df = len(y)-X.shape[1]
        if df <= 0:
            raise ValueError("no residual degrees of freedom")
        tau2 = max(0., (y@P@y-df)/np.trace(P@H))
    def calc(t):
        V = S+t*H
        W = np.linalg.inv(V)
        I = X.T@W@X
        C = np.linalg.inv(I)
        b = C@X.T@W@y
        err = y-X@b
        q = err@W@err
        return np.linalg.slogdet(V)[1]+np.linalg.slogdet(I)[1]+q,b,C,q
    if tau2 is None:
        r = minimize_scalar(lambda t:calc(t)[0],bounds=(0,5),method='bounded')
        tau2 = 0. if calc(0)[0]<=r.fun else r.x
    _,b,C,q = calc(tau2)
    idx = np.r_[0,np.flatnonzero(active)+1]
    full = np.full(6,np.nan)
    cov = np.full((6,6),np.nan)
    full[idx] = np.r_[0,b]
    cov[np.ix_(idx,idx)] = np.pad(C,((1,0),(1,0)))
    return full,cov,tau2,q


def relative(b,C,i,j):
    delta=b[i]-b[j]
    half=1.96*np.sqrt(C[i,i]+C[j,j]-2*C[i,j])
    return np.exp([delta,delta-half,delta+half])


def grid():
    for k,order,n,t in product(range(186,190),permutations([16,17,18]),
                               (False,True),(0,.01,.04,.25,1)):
        d = trials(k)
        d[37] = [(i,c,60) for i,c in zip((0,3,5),order)]
        if n:
            d[44] = [(i,c,750) for i,c,_ in d[44]]
        b,C,_,_ = fit(d,t)
        yield (*relative(b,C,5,0), int(np.argmin(b)))


def report(z):
    for k in range(186,190):
        b,C,t,q = fit(trials(k),"DL")
        i,j = np.tril_indices(6,-1)
        delta = b[i]-b[j]
        print(k,"DL",t,"Q",round(q,4),"vs IM",np.exp(b).round(4),
              "VS/IM",relative(b,C,5,0).round(4))
        for sign in [1,-1]:
            e = delta-sign*z[i,j]
            print("sign",sign,"direction matches",sum(delta*sign*z[i,j]>0),
                  "median absolute log error",round(np.median(abs(e)),4),
                  "excluding hCG max",round(max(abs(e[(i!=1)&(j!=1)])),4))
    d = trials(188)
    for omit in [None,*d]:
        b,C,t,_ = fit({i:a for i,a in d.items() if i!=omit},"DL")
        print("omit",omit,"DL",round(t,4),relative(b,C,5,0).round(4),NAMES[np.nanargmin(b)])
    b,C,t,_ = fit(d)
    print("REML",round(t,6),relative(b,C,5,0).round(4))
    g = np.array(list(grid()))
    print(len(g),"range",g.min(0),g.max(0),"upper below one",sum(g[:,2]<1))


def check_rows(key, expected):
    from xml.etree import ElementTree as ET
    rows = [[" ".join("".join(c.itertext()).split()) for c in r]
            for r in ET.fromstring(fetch(key,"xml")).findall(".//table-wrap//tr")]
    for cells in expected:
        if sum(all(any(x in c for c in row) for x in cells) for row in rows)!=1:
            raise ValueError((key,cells))


if __name__ == "__main__":
    check_rows("PMC10293378",[["63/231","186/421"],["17/60","16/60","18/60"]])
    check_rows("PMC4519178",[["235/721","230/726"]])
    name,labels,table,_ = list(panels(fetch(REVIEW,"pdf")))[1]
    if name!="birth" or tuple(labels)!=NAMES or next(trial_counts(fetch(TRIAL,"xml")))!=[
            (a,n) for _,a,n in trials(188)[22]]:
        raise ValueError("check trial or network mapping")
    report(recover(table)[0])
