"""Numeric transcription, Gassner et al. doi:10.1002/pmrj.12891, PDF pp 10–12.
Within each study in figure order: climbing change, SD, control change, SD.
"""
from itertools import product
from math import sqrt, erfc
from statistics import mean

def study(a,b,*data):
    assert len(data)%4==0
    return [(a,b,*data[i:i+4]) for i in range(0,len(data),4)]

physical=[
 study(27,28,11.3,21.9762,1.2,3.1658,15.6,30.3388,3.6,9.4974,7,13.6136,2.2,5.804,
       83.9,163.1685,36.6,96.5571,86.8,168.8084,53.2,140.3508,
       102.1,198.5637,31.5,83.1024,93.2,181.255,48.8,128.7428),
 study(14,14,8.8,41.3,8.38,25.2,15.2,22.8,12.64,23,11.85,11.6,-1.29,11.5,
       17,11.8,.85,16.8,25,33.4,17.3,25.8),
 study(15,15,27.2,6.1,25,8.3,26.4,9,24,1.6,27.4,28.8847,18.2,19.1862,
       16.9,17.8158,11.7,12.334,13.6,14.3369,13,13.7044,23.6,24.8788,10.4,10.9635,
       17.8,4.5,14.7,1.6,28.4,14.2,27.2,9.1),
 study(15,15,-7.06,9.8761,.12,12.2386)]
mental=[
 study(14,14,13,16.2,18.05,16.1,16.73,36,18.02,42.4,12.2,11.8,16.35,19.7),
 study(64,69,3.2,7.2,1.3,6.4,-3.4,4.3,-2,4,3.5,6.6,1,5.3,-8.4,10.4,-3,9.3,3.6,4.2,1.7,4.3),
 study(22,25,6.32,8.49,.6,5.39,-5.09,8.23,-1.28,6.48,2.09,6.02,1.12,10.01,
       -6.27,5.64,-1.4,6.94,-4.77,4.8,-1.8,3.25,-2.77,6.03,-1.52,9.13,
       3.72,6.96,-.2,5.58,3.91,6.16,.8,6.06),
 study(23,24,7.35,7.8,2.38,8.75,-3.7,8.87,-.08,6.22,-8.26,9.36,-2.92,11.85,
       6.22,10.41,.88,7.51,-4.09,5.63,1.42,9.99,-5.78,7.35,-1.13,5.94,
       -5.96,9.55,-.29,8.08,-7.78,7.12,-.67,8.52,4.3,7.31,-.54,9.27,
       5.7,7.97,4.29,7.75,-6.65,8.24,-.58,6.04)]
social=[study(14,14,10.2,17.5,11.63,19.4),study(64,69,-3.5,6.2,-3,5.8),
        study(22,25,-5.23,7.07,-1.76,4.63,.95,8.85,2.2,5.13),
        study(23,24,-6.87,8.84,-1.21,7.08,3.48,5.82,.96,6.3)]

def effect(row):
    a,b,x,s,y,t=row
    n=a+b
    g=(1-3/(4*n-9))*(x-y)/sqrt(((a-1)*s*s+(b-1)*t*t)/(n-2))
    return g,n/(a*b)+g*g/(2*(n-3.94))

def pool(effects):
    g,v=zip(*effects)
    w=[1/x for x in v]
    def avg(w):return sum(a*b for a,b in zip(w,g))/sum(w)
    mu=avg(w)
    q=sum(a*(b-mu)**2 for a,b in zip(w,g))
    tau2=max(0,(q-len(g)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    w=[1/(x+tau2) for x in v]
    mu,se=avg(w),1/sqrt(sum(w))
    return mu,mu-1.96*se,mu+1.96*se,erfc(abs(mu)/se/sqrt(2)),q

def show(tag,r):print(tag,*(round(x,5) for x in r))

for groups in [physical,mental,social]:
    rows=sum(groups,[])
    print(len(rows),sum(r[0]+r[1] for r in rows))
    show('all',pool(map(effect,rows)))
    vals=[pool(map(effect,subset)) for subset in product(*groups)]
    print(len(vals),sum(v[1]>0 for v in vals),sum(v[2]<0 for v in vals))
karg=list(map(effect,mental[1]))
show('Karg raw', [g for g,v in karg])
show('Karg means',[mean(g for g,v in karg),mean(-g if i in (0,2,4) else g for i,(g,v) in enumerate(karg))])
dep=[mental[1][3],mental[2][3],mental[3][2]]
show('depression',pool(map(effect,dep)))
# Direction sensitivity, leaving all other physical rows as printed.
rev=[]
for subset in product(*physical):
    e=list(map(effect,subset))
    g,v=e[-1]
    rev.append(pool(e[:-1]+[(-g,v)]))
print('physical final row reversed',len(rev),sum(v[1]>0 for v in rev))
for groups,expected in zip([physical,mental,social],
        [(.37,.23,.52,20.60),(-.11,-.31,.09,103.47),(-.19,-.49,.11,9.08)]):
    g,l,u,p,q=pool(map(effect,sum(groups,[])))
    assert tuple(round(x,2) for x in (g,l,u,q))==expected
assert round(pool(map(effect,sum(mental,[])))[3],2)==.30
