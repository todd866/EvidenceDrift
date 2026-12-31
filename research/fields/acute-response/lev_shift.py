from math import exp,log,sqrt,erfc
def mh(rows,correct=True):
    # (drug events, drug total, control events, control total)
    s=[(a+.5,n+1,b+.5,m+1) if correct and min(a,b)==0 else (a,n,b,m) for a,n,b,m in rows]
    l=sum(a*m/(n+m) for a,n,b,m in s)
    r=sum(b*n/(n+m) for a,n,b,m in s)
    theta=log(l/r)
    se=sqrt(sum((a+b)*n*m/(n+m)**2-a*b/(n+m) for a,n,b,m in s)/(l*r))
    return [round(exp(theta+i*1.96*se),3) for i in (0,-1,1)],round(erfc(abs(theta/se)/sqrt(2)),4)
samb=(1,215,0,214)
for trial in [[(2,178,1,176),(2,180,1,176)],[(4,358,1,176)],[(4,537,1,176)]]:
    print(trial,mh(trial+[samb]),mh(trial+[samb],False))
assert mh([(2,178,1,176),(2,180,1,176),samb])==([2.169,.489,9.624],.3083)
# Allow every pooled missing assessment to come from Asnis as an outer check.
limits=[mh([(4,n,1,m),samb])[0][0] for n in range(537-11,538) for m in range(176-7,177)]
print('assessed denominator sensitivity',min(limits),max(limits))
def wilson(x,n):
    z=1.95996398454
    p=x/n
    center=(p+z*z/(2*n))/(1+z*z/n)
    delta=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return center-delta,center+delta
def diff(x,n,y,m):
    a,b=wilson(x,n)
    c,d=wilson(y,m)
    p,q=x/n,y/m
    return [round(100*t,3) for t in (p,q,p-q,p-q-sqrt((p-a)**2+(d-q)**2),p-q+sqrt((b-p)**2+(q-c)**2))]
for args in [(312,1294,169,754),(111,1010,51,593),(73,264,36,150),(5,1294,1,754),(4,264,0,150),(1,1010,1,593)]:
    print(args,diff(*args))
# Rows: maximum during treatment given baseline category. Placebo then active.
for none,ideation in [((541,51,1),(36,114,0)),((898,111,1),(73,187,4))]:
    print('shift sample',sum(none)+sum(ideation),'behavior',none[2]+ideation[2])
assert 1010+264==1274 and 593+150==743
assert 111+51-4-2==156
