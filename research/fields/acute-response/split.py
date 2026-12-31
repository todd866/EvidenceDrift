from check import data,pool
from math import exp, log, sqrt, erfc
acute=[(n,m,a,b) for n,m,_,_,a,b in data]
west=(104,105,61,70)
japan=(101,102,71,57)
assert tuple(map(sum,zip(west,japan)))==acute[-1]
def odds(r):
    n,m,a,b=r
    return a*(m-b)/(b*(n-a))
def var(r):
    n,m,a,b=r
    return 1/a+1/b+1/(n-a)+1/(m-b)
z=log(odds(west)/odds(japan))/sqrt(var(west)+var(japan))
print('separate ORs',odds(west),odds(japan),'contrast p',erfc(abs(z)/sqrt(2)))
for label,rows in [('pooled',acute),('separate',acute[:-1]+[west,japan]),
                   ('no imputation',acute[:5]+acute[6:-1]+[west,japan]),
                   ('sertraline review', [acute[9],(126,124,61,63)]),
                   ('mirtazapine review',acute[9:11])]:
    print(label,pool(rows))

assert tuple(round(v,2) for v in pool(acute[:-1]+[west,japan])[:3])==(1.20,.99,1.45)
assert pool(acute)[3]<.05<pool(acute[:-1]+[west,japan])[3]
assert acute[10]==(124,126,61,63)
assert round(pool(acute[9:11])[0],2)==.97
assert round(pool([acute[9],(126,124,61,63)])[0],2)==.94

# Alternative estimators. Published event counts, randomised denominators.
import numpy as np
from statsmodels.stats.meta_analysis import combine_effects
from statsmodels.stats.contingency_tables import StratifiedTable
for rows in [acute,acute[:-1]+[west,japan]]:
    t=StratifiedTable([np.array([[a,n-a],[b,m-b]]) for n,m,a,b in rows])
    print('fixed MH',t.oddsratio_pooled,t.oddsratio_pooled_confint())
    for method in ['iterated','chi2']:
        out=combine_effects(np.array([log(odds(r)) for r in rows]),
                            np.array([var(r) for r in rows]),method_re=method)
        if out.tau2<0: continue  # statsmodels DL can return a negative variance
        print(method,'tau2',out.tau2,'OR',exp(out.mean_effect_re),
              'normal',np.exp(out.conf_int()[1]),'HKSJ-t',np.exp(out.conf_int(use_t=True)[3]))
