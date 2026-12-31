"""Ielmini Figs 2-3. Compare odds and risk ratios before and after removing Thase."""
from math import exp,log,sqrt
from fractions import Fraction as F
# Bradley, Greden, Han, Perez, Thase, Winner. Events and totals per arm.
r=[(140,285,121,295),(146,560,121,607),(28,39,13,30),(64,155,56,161),(205,760,148,781),(9,25,5,24)]
m=[(190,297,129,282),(86,560,61,607),(18,39,7,30),(48,155,46,161),(138,760,83,781),(5,25,2,24)]
def mh(rows):
    R=S=pr=psqr=qs=0
    for a,n,c,t in rows:
        b,d,N=n-a,t-c,n+t
        u,v,p,q=a*d/N,b*c/N,(a+d)/N,(b+c)/N
        R+=u
        S+=v
        pr+=p*u
        psqr+=p*v+q*u
        qs+=q*v
    se=sqrt((pr/R**2+psqr/(R*S)+qs/S**2)/2)
    return [R/S*exp(z*se) for z in [0,-1.96,1.96]]
def mh_risk(rows):
    # Standard stratified Mantel-Haenszel RR and large-sample variance.
    x=y=z=A=B=C=F(0)
    for a,n,c,t in rows:
        N=n+t
        x+=F(a*t,N)
        y+=F(c*n,N)
        z+=F(n*t*(a+c)-a*c*N,N*N)
        A+=F(a*(t-c),N)
        B+=F((n-a)*c,N)
        C+=F(a*c,N)
    assert (x,y)==(A+C,B+C)
    assert 1 < x/y < A/B and abs(float(A/B)-mh(rows)[0]) < 1e-10
    return [float(x/y)*exp(q*sqrt(z/(x*y))) for q in [0,-1.96,1.96]]

for a,expected in [(r,[1.49,1.29,1.73]),(m,[1.78,1.50,2.10])]:
    assert [round(x,2) for x in mh(a)]==expected
    for keys in ['BGHPTW','BGHPW','GHPW']:
        subset=[v for k,v in zip('BGHPTW',a) if k in keys]
        print(keys,sum(n+t for _,n,_,t in subset), "OR then RR",*[round(x,5) for x in mh(subset)+mh_risk(subset)])
    for risk in [.1,.2,.3]:
        print('control',risk,'RR at printed OR',expected[0]/(1+risk*(expected[0]-1)))
assert [n*p//1000 for n,p in zip([760,781]*2,[270,190,182,107])]==[205,148,138,83]
