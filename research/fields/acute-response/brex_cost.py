"""Table 3 and Figures 3-4, Seetasith et al. doi:10.2147/CEOR.S220007.
Order within each pair is brexpiprazole then quetiapine XR.
"""
from fractions import Fraction as F
full, kept = (844,688),(397,397)
def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))
out=subtract(full,kept)
for event,a,b in [('hospital',(56,86),(26,39)),('ED',(143,189),(74,87))]:
    gaps=[]
    for group,c,n in [('full',a,full),('matched',b,kept),('outside',subtract(a,b),out)]:
        rates=[100*F(x,y) for x,y in zip(c,n)]
        gaps.append(rates[0]-rates[1])
        print(event,group,c,n,*[round(float(v),3) for v in rates+[gaps[-1]]])
    print('relative shrinkage',round(float(1-gaps[1]/gaps[0]),4))
# Bounds account for nearest-dollar display. No sampling uncertainty included.
for label,a,b in [('total',(13821,13235),(12810,13693)),
                  ('medical',(6421,8545),(5719,8602)),
                  ('pharmacy',(7401,4691),(7091,5091))]:
    means=[F(n*x-k*y,n-k) for n,x,k,y in zip(full,a,kept,b)]
    error=sum(F(n+k,2*(n-k)) for n,k in zip(full,kept))
    diff=means[0]-means[1]
    print(label,*[round(float(v),2) for v in means+[diff,diff-error,diff+error]])
