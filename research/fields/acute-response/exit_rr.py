"""Chien et al. CD010880.pub2, analysis 1.23 long term. No zero cells."""
from math import log, exp, sqrt

def pool(cook):
    rows = [(4,56,5,50),(30,114,52,102)]
    if cook:
        rows.insert(1,(cook[0],276,cook[1],279))
    y = [log(a*m/(b*n)) for a,n,b,m in rows]
    w = [1/(1/a-1/n+1/b-1/m) for a,n,b,m in rows]
    mh = log(sum(a*m/(n+m) for a,n,b,m in rows)/sum(b*n/(n+m) for a,n,b,m in rows))
    q = sum(t*(x-mh)**2 for x,t in zip(y,w))
    df = len(rows)-1
    tau = max(0,(q-df)/(sum(w)-sum(t*t for t in w)/sum(w)))
    weights = [1/(1/t+tau) for t in w]
    est = sum(x*t for x,t in zip(y,weights))/sum(weights)
    radius = 1.96/sqrt(sum(weights))
    return tuple(round(x,2) for x in (exp(est),exp(est-radius),exp(est+radius),q,tau,100*max(0,1-df/q)))

for scenario in [(68,11),(25,11),(276-220,279-228),(51,11),None]:
    print(scenario, pool(scenario))

assert pool((68,11)) == (1.34,.19,9.22,53.42,2.73,96.26)
assert pool(None)[:3] == (.53,.37,.75)
assert pool((25,11))[:3] == (.95,.32,2.83)
assert pool((56,51))[:3] == (.75,.40,1.40)
assert 25*68 == 17*100 and 25+43-17 == 51
# Confirm that the hope and agency contrasts use endpoint scores.
for a,s,n,b,t,m,expected in [
    (22.47,4.39,221,22.07,4.06,228,(.40,-.38,1.18)),
    (22.76,4.68,212,22.16,4.21,222,(.60,-.24,1.44)),
    (11.20,2.50,223,10.88,2.47,231,(.32,-.14,.78)),
    (11.33,2.70,215,10.92,2.59,223,(.41,-.09,.91))]:
    r = 1.96*sqrt(s*s/n+t*t/m)
    assert tuple(round(z,2) for z in (a-b,a-b-r,a-b+r)) == expected
