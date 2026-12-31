"""Recalculate two disagreements with public summaries. No paired records reconstructed."""
from math import sqrt
from scipy.stats import t,ttest_ind_from_stats,norm
def unpaired(a,sa,b,sb):
    n,m=23,26
    pooled=((n-1)*sa**2+(m-1)*sb**2)/(n+m-2)
    u,v=sa**2/n,sb**2/m
    for eq,se,df in [(True,sqrt(pooled*(1/n+1/m)),n+m-2),(False,sqrt(u+v),(u+v)**2/(u*u/(n-1)+v*v/(m-1)))]:
        p=2*t.sf(abs(a-b)/se,df)
        assert abs(p-ttest_ind_from_stats(a,sa,n,b,sb,m,equal_var=eq).pvalue)<1e-10
        ci=[a-b+sign*t.ppf(q,df)*se for q in (.975,.95) for sign in (-1,1)]
        print('pooled' if eq else 'Welch',*[round(float(x),6) for x in (a-b,se,df,p,*ci)])
print('difference SE df two-sided-p 95-bounds 90-bounds')
print('article at 12 months')
unpaired(78,17.9,77.8,19.3)
print('registry at labelled 6 months')
unpaired(79.95,17.86,77.78,19.33)
# Give the 78 the entire unit of rounding. Minimum possible standard errors,
# maximum absolute contrast and lighter-tailed normal bound for either t test.
se0=min(sqrt(17.85**2/23+19.25**2/26),sqrt((22*17.85**2+25*19.25**2)/47*(1/23+1/26)))
bound=2*norm.sf(.75/se0)
assert bound>.88
print('lower p bound under rounding',round(float(bound),6))
lo,hi=-5.4871,1.2139
mid,half=(lo+hi)/2,(hi-lo)/2
print('tic interval midpoint and half-width',round(mid,5),round(half,5))
for df in [36,37,38,39]:
    p=2*t.sf(abs(mid)*t.ppf(.975,df)/half,df)
    print('hypothetical symmetric t',df,round(float(p),7))
    if df==38:assert round(float(p),4)==.2045
