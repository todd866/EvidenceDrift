"""Aggregate forest-plot sensitivity. No participant data required."""
from math import sqrt, erfc, isclose

# Active mean, SD, n and sham mean, SD, n. Wu Figures 2-6.
hein=(11.2,5.9,18,11.5,6.7,19)
rong=(15.2,6.3,88,20.6,5.6,60)
tu=(17.29,5.72,17,23.2,4.53,20)
plots=[
    [hein,rong,tu],
    [(48.3,12,88,59.1,9.2,60),(53.29,14.35,17,61.15,9.17,20)],
    [(15.3,9.7,18,25.6,14.2,19)],
    [(10.5,6.6,88,11.3,3.8,60),(11.65,4.77,17,13.65,3.72,20)],
    [(43.5,11,88,50,7.9,60),(47.76,11.64,17,54.6,6.22,20)]]

def pool(rows,random=False):
    d=[a-b for a,_,_,b,_,_ in rows]
    v=[s*s/n+t*t/m for _,s,n,_,t,m in rows]
    w=[1/x for x in v]
    def mean():
        return sum(a*b for a,b in zip(w,d))/sum(w)
    mu=mean()
    q=sum(a*(b-mu)**2 for a,b in zip(w,d))
    if random and len(d)>1:
        tau=max(0,(q-len(d)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
        w=[1/(x+tau) for x in v]
    mu=mean()
    se=1/sqrt(sum(w))
    return mu,mu-1.96*se,mu+1.96*se,erfc(abs(mu/se)/sqrt(2))

for i,(rows,expected) in enumerate(zip(plots,[(-4.23,-7.15,-1.31),(-10.34,-13.48,-7.20),
        (-10.30,-18.10,-2.50),(-1.12,-2.56,.32),(-6.57,-9.30,-3.84)]),2):
    result=pool(rows,i==2)
    assert all(isclose(a,b,abs_tol=.0051) for a,b in zip(result,expected))
    print(i,*result)
    if len(rows)==2: print('parent only',*pool(rows[:1]))

# If 88 covers all hospitals with the same people on all four scales,
# bound H3 counts allowing +/- 0.05 rounding on all three means.
means=[(152,215,160),(483,504,485),(105,139,109),(435,483,441)]
possible=[k for k in range(89) if all(abs((88-k)*x+k*y-88*z)<=88 for x,y,z in means)]
print('compatible H3 counts',possible)
print('Tu as in manuscript',pool([hein,rong,(17.29,5.72,17,23.16,4.65,19)],True))
print('omit nested',pool([hein,rong],True))
print('fixed sensitivity',pool([hein,rong]))
for k in possible:
    print('two hospitals',88-k,pool([hein,(15.2,6.3,88-k,20.6,5.6,60)],True))
print('three hospitals',pool([hein,(16,6.5,88,20.6,5.6,60)],True))
print('randomised report alone',pool([hein]))
