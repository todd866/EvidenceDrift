"""Figure 4 of O'Connor et al. 2023. Random effects, REML and Knapp-Hartung."""
from math import exp, log, sqrt
from scipy.optimize import minimize_scalar
from scipy.stats import t

# Intervention events, total, comparison events, total, printed OR and CI.
data = [
(22,196,22,206,1.06,.57,1.98),
(172,6230,162,6187,1.06,.85,1.31),
(3,46,3,47,1.02,.20,5.35),
(4,116,7,120,.58,.16,2.02),
(8,73,4,75,2.18,.63,7.60),
(3,46,5,45,.56,.13,2.49),
(11,225,10,264,1.31,.54,3.13),
(0,10,0,10,1,.02,55.27),
(1,221,1,191,.86,.05,13.90),
(1,31,1,32,1.03,.06,17.28),
(18,48,21,53,.77,.29,2.03),
(12,52,23,49,.34,.14,.80)]

def count(a,n,c,m):
    b,d = n-a,m-c
    if min(a,b,c,d)==0:
        a,b,c,d = [x+.5 for x in (a,b,c,d)]
    return log(a*d/(b*c)),1/a+1/b+1/c+1/d

def pool(rows):
    def fit(tau2):
        w = [1/(v+tau2) for y,v in rows]
        mu = sum(y*r for (y,v),r in zip(rows,w))/sum(w)
        q = sum(r*(y-mu)**2 for (y,v),r in zip(rows,w))
        return log(sum(w))-sum(map(log,w))+q,mu,q,w
    tau2 = minimize_scalar(lambda u:fit(u)[0],bounds=(0,5),method='bounded',
                           options={'xatol':1e-12}).x
    if fit(0)[0]<=fit(tau2)[0]:
        tau2=0
    _,mu,q,w = fit(tau2)
    df = len(rows)-1
    delta = t.ppf(.975,df)*sqrt(q/df/sum(w))
    return [round(v,5) for v in (exp(mu),exp(mu-delta),exp(mu+delta),tau2,max(w)/sum(w))]

print('total participants and events',sum(n+m for a,n,c,m,*_ in data),sum(a+c for a,n,c,m,*_ in data))
for mode in ['printed','counts']:
    rows = [(log(o),(log(u/l)/3.92)**2) if mode=='printed' else count(a,n,c,m)
            for a,n,c,m,o,l,u in data]
    rest = rows[:1]+rows[2:]
    print(mode, 'OR, lower, upper, tau^2, largest weight')
    for name,subset in [('all',rows),('omit',rest),
                        ('skills instead',rest+[count(206,6227,162,6187)]),
                        ('combine offers',rest+[count(378,12457,162,6187)])]:
        print(name,pool(subset))
assert sum(n+m for a,n,c,m,*_ in data) == 14573
assert sum(a+c for a,n,c,m,*_ in data) == 514
assert sum(a+c for a,n,c,m,*_ in data[1:2]) == 334
assert round(exp(count(172,6230,162,6187)[0]),2)==1.06
assert round(exp(count(18,48,21,53)[0]),2)==.91
