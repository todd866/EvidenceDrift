"""Reconstruct Figure 2 from displayed AUCs and Supplementary Table 2 sample sizes."""
from math import atanh, tanh, sqrt, log
from scipy.optimize import minimize_scalar
from statistics import mean

# SVM, decision tree, logistic, neural net, KNN in review order.
data = {
'Fast': (309,[68,70],[70],[],[],[]),
'Gong': (2085,[68],[72,76,74,76],[70],[],[]),
'Hama': (274,[],[],[89,87,85],[95],[]),
'Ryu': (75,[71],[74],[],[],[70]),
'Song': (385,[],[90,90,90],[85],[],[]),
'Zhang': (81,[],[90,96],[],[],[]),
'QiuX': (503,[],[77],[],[73],[]),
'Chen': (15366,[],[71],[],[],[]),
'deMan': (410,[],[],[78],[],[]),
'Cheng': (259,[],[],[72,59,59,67,75],[],[]),
'QiuHC': (698,[],[],[73,77,81],[],[]),
'Tu': (1205,[],[],[74,77,81],[],[]),
'Luo22': (202,[],[],[77],[],[]),
'Piechota': (96,[],[],[88],[],[]),
'Luo23': (206,[],[],[70],[],[]),
'Li': (374,[],[],[93],[],[])}

def estimate(rows):
    def fit(t):
        w = [1/(v+t) for y,v in rows]
        mu = sum(a*y for a,(y,v) in zip(w,rows))/sum(w)
        q = sum(a*(y-mu)**2 for a,(y,v) in zip(w,rows))
        return mu,q,1/sqrt(sum(w)),q+log(sum(w))-sum(map(log,w))
    fixed,q,se,_ = fit(0)
    t = minimize_scalar(lambda v:fit(v)[3],bounds=(0,3),method='bounded',
                        options={'xatol':1e-12}).x
    mu,_,se,_ = fit(t)
    return tuple(round(x,5) for x in (q,tanh(fixed),tanh(mu),tanh(mu-1.96*se),tanh(mu+1.96*se)))

def scenario(omit,collapse):
    total, fitted = [], {}
    for i in range(1,6):
        rows = []
        for key,v in data.items():
            if key in omit or not v[i]:
                continue
            scores = [atanh(y/100) for y in v[i]]
            if collapse:
                scores = [mean(scores)]
            rows.extend((s,1/(v[0]-3)) for s in scores)
        total.extend(rows)
        if len(rows)>1:
            fitted[i] = estimate(rows)[2]
    print('omit',omit,'collapse',collapse,'rows',len(total),'REML-like',fitted,
          'overall' if not collapse else 'families only',estimate(total) if not collapse else '')
    return fitted

assert len(data)==16 and sum(len(s) for v in data.values() for s in v[1:])==41
assert [k for k,v in data.items() if v[2] and v[3]] == ['Gong','Song']
assert [k for k,v in data.items() if v[5]] == ['Ryu']
original = scenario([],False)
assert round(original[2],2)==.83 and round(original[3],2)==.79
scenario([],True)
scenario(['Song'],False)
changed = scenario(['Song'],True)
assert original[2]>original[3] and changed[2]<changed[3]
for i in [2,3]:
    scores = [v[i] for k,v in data.items() if k!='Song' and v[i]]
    print(i, 'equal paper mean',mean(map(mean,scores))/100)
