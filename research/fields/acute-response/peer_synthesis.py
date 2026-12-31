"""White 2020 Figs 3–4 and Chien 2019 analyses 1.15, 1.23, 1.24."""
from contextlib import redirect_stdout
from io import StringIO
from math import sqrt, log, exp
with redirect_stdout(StringIO()):
    from absence import pool, g

recovery = [(85.66,15.9,122,80.52,16.54,116),(60,13,128,58,70,127),
            (81.92,10.68,50,77.97,10.68,50)]
empower = [(39.31,5.41,122,39.09,5.37,116),(26,6.72,74,23.8,7.13,54),
           (2.94,.28,50,2.83,.28,50),(52.28,18.13,26,45.78,10.82,27)]
def show(name,rows):
    ci,q,w = pool(rows)
    out = tuple(round(x,3) for x in ci)
    print(name,out,'Q',round(q,2),'weight', round(w[0],1))
    return tuple(round(x,2) for x in ci)
show('recovery',recovery)
show('empowerment',empower)
for n in (122,66):
    show('activation follow-up '+str(n),[(40.34,5.50,n,38.76,5.01,116)]+empower[1:])
show('omit Chinman recovery',recovery[1:])
show('omit Chinman empowerment',empower[1:])
show('activation alone',[(40.34,5.50,66,38.76,5.01,116),empower[-1]])
# Change in arm gap, standardized by pooled endpoint SD. Diagnostic only.
show('recovery gap change',[(85.66-85,15.9,122,80.52-78.30,16.54,116)]+recovery[1:])

def md(diff,s,t,n,m):
    radius=1.96*sqrt(s*s/n+t*t/m)
    print('MD',n,m,round(diff-radius,3),round(diff+radius,3))
    return diff-radius
for n,m in [(114,102),(74,54),(84,50)]:
    md(2.2,6.72,7.13,n,m)
for n,m in [(114,102),(86,61)]:
    md(4.1,12.55,15.33,n,m)
show('omit Johnson',recovery[:1]+recovery[2:])
for sd in (7,13,16,42,44):
    show('Johnson SD '+str(sd),[recovery[0],(60,13,128,58,sd,127),recovery[2]])

# DerSimonian-Laird random risk ratios using MH centring, 0.5 correction
# to all four cells only for Kelly's zero-event arm.
medium=[(4,41,11,39),(4,32,2,31),(.5,13,3.5,13),(28,114,41,102),(3,11,3,14),(42,168,58,165)]
def risk(rows):
    y=[log(a*m/(b*n)) for a,n,b,m in rows]
    w=[1/(1/a-1/n+1/b-1/m) for a,n,b,m in rows]
    mh=log(sum(a*m/(n+m) for a,n,b,m in rows)/sum(b*n/(n+m) for a,n,b,m in rows))
    q=sum(t*(x-mh)**2 for x,t in zip(y,w))
    tau=max(0,(q-len(rows)+1)/(sum(w)-sum(t*t for t in w)/sum(w)))
    weights=[1/(1/t+tau) for t in w]
    est=sum(x*t for x,t in zip(y,weights))/sum(weights)
    radius=1.96/sqrt(sum(weights))
    print('RR',*[round(exp(est+c*radius),3) for c in (-1,0,1)],round(q,2))
risk(medium)
risk(medium[:-1]+[(44,170,64,167)])
risk(medium[:3]+medium[4:5])
assert show('verify recovery',recovery)==(.22,.01,.42)
assert show('verify empowerment',empower)==(.23,.04,.42)
assert md(2.2,6.72,7.13,114,102)>0>md(2.2,6.72,7.13,74,54)
assert 70-.5 > 44*sqrt(2)
# Generic inverse variance sensitivity for recovery, applying a design effect
# to the Chinman sampling variance only. Six equal clusters approximated.
def clustered(icc):
    vals=[g(*r) for r in recovery]
    vals[0]=(vals[0][0],vals[0][1]*(1+(238/6-1)*icc))
    w=[1/v for x,v in vals]
    mu=sum(x*t for (x,v),t in zip(vals,w))/sum(w)
    q=sum(t*(x-mu)**2 for (x,v),t in zip(vals,w))
    tau=max(0,(q-2)/(sum(w)-sum(t*t for t in w)/sum(w)))
    w=[1/(v+tau) for x,v in vals]
    mu=sum(x*t for (x,v),t in zip(vals,w))/sum(w)
    radius=1.96/sqrt(sum(w))
    return tuple(round(z,4) for z in (mu,mu-radius,mu+radius))
for icc in (0,.01,.02,.05,.1):
    print('ICC',icc,clustered(icc))
def combined(sd,icc):
    saved=recovery[1]
    try:
        recovery[1]=(60,13,128,58,sd,127)
        return clustered(icc)
    finally:
        recovery[1]=saved
for sd in (13,16,42,70):
    print('joint',sd,[combined(sd,i) for i in (0,.01,.05,.1)])
