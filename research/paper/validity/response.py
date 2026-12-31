"""Secondary analysis of randomised allocation. All joint witnesses are synthetic."""
from fractions import Fraction as F
from math import sqrt,lcm
from collections import Counter
from pathlib import Path
from hashlib import sha256
import csv

def bands(r,confirmed):
    d=sum(r['RDEF'+str(i)] in ('Y' if confirmed else 'YC') for i in range(1,9))
    return min(3,(int(r['AGE'])>=75)+2*(r['RCONSC']!='F')+(d>=3)+(d>=5))

def joint(c,t):
    n=lcm(c.denominator,t.denominator)
    C,T=int(n*c),int(n*t)
    out=[]
    for h in [max(0,C-T),min(C,n-T)]:
        b,d,g=T+h-C,C-h,n-T-h
        assert min(h,b,d,g)>=0 and h+d==C and b+d==T and h+b+d+g==n
        out.append(tuple(F(i,n) for i in [h,b,d,g]))
    return out

def est(x,y):
    a,n,m=x
    b,k,l=y
    p,q=F(a,n),F(b,k)
    return p-q,p*(1-p)/n+q*(1-q)/k,F(a,n+m)-F(b+l,k+l),F(a+m,n+m)-F(b,k+l)

def add(u,v,scale=1):
    lo,hi=sorted((scale*v[2],scale*v[3]))
    return u[0]+scale*v[0],u[1]+scale**2*v[1],u[2]+lo,u[3]+hi

def show(name,v):
    d,s,lo,hi=v
    se=sqrt(s)
    print(name,*(round(float(1000*z),3) for z in (d,d-1.96*se,d+1.96*se,lo,hi)))

def analyse(rows,confirmed=False):
    counts=Counter()
    for r in rows:
        y=r["OCCODE"]
        assert y in {"0","1","2","3","4","9"} and r['RXASP'] in ('Y','N')
        assert all(r['RDEF'+str(i)] in ('C','N','Y') for i in range(1,9))
        counts[bands(r,confirmed),r['RXASP'],y]+=1
    def arm(group,arm):
        def total(codes):return sum(counts[j,arm,k] for j in group for k in codes)
        return total('12'),total('1234'),total('09')
    print("band control (events,known,missing) aspirin (events,known,missing) risks")
    cases=[]; controls=[]
    worlds=[[F(0)]*4 for _ in range(2)]
    for i in range(4):
        c,t=arm([i],'N'),arm([i],'Y')
        p,q=F(*c[:2]),F(*t[:2])
        print(i,c,t,round(float(p),5),round(float(q),5))
        cases.append(c[0]); controls.append(c[1]-c[0])
        weight=F(sum(c[1:])+sum(t[1:]),len(rows))
        for w,table in zip(worlds,joint(p,q)):
            for j,val in enumerate(table): w[j]+=weight*val
    score=sum(a*(sum(controls[:i])+controls[i]/2) for i,a in enumerate(cases))
    print("AUC",round(score/(sum(cases)*sum(controls)),5))
    print("per 1000: estimate 95%-low high missing-low high")
    v=[]
    for group,name in [([0,1],"low"),([2,3],"high")]:
        c,t=arm(group,'N'),arm(group,'Y')
        weight=F(sum(c[1:])+sum(t[1:]),len(rows))
        benefit=est(c,t)
        show(name+"_benefit",benefit)
        v.append(benefit)
        show(("high" if name=="low" else "low")+"_only_minus_all",add((0,0,0,0),benefit,weight))
    show("high_minus_low_benefit",add(v[1],v[0],-1))
    print("synthetic per 1000: helped harmed adverse_both adverse_neither")
    for w in worlds:
        assert sum(w)==1
        print(*(round(float(1000*z),3) for z in w))
    assert worlds[0][0]-worlds[0][1]==worlds[1][0]-worlds[1][1]

if __name__=="__main__":
    assert sha256(Path("IST.rda").read_bytes()).hexdigest()=="e32ecb5aeedd18a41584e855e1d25fff358577880856ad9fd15048ef89978116"
    with open("ist.csv") as f:rows=list(csv.DictReader(f))
    assert len(rows)==19435
    for label,subset,confirmed in [("primary",rows,False),("no heparin",[r for r in rows if r['RXHEP']=='N'],False),("confirmed only",rows,True)]:
        print(label,len(subset))
        analyse(subset,confirmed)
