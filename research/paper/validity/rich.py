"""Aggregate sensitivity calculations from PMID 33739197 and RICH-2 Table 2."""
from math import sqrt
from scipy.stats import t

for name,difference,s1,s2 in [('relative oedema',2.02-1.77,.27,.39),
                             ('resolution',49.25-41.92,9.17,9.14)]:
    a,b = s1**2/20,s2**2/20
    se = sqrt(a+b)
    for df in [38,19*(a+b)**2/(a*a+b*b)]:
        h = t.ppf(.975,df)*se
        print(name,'df, estimate, limits, p',*[round(x,5) for x in
              [df,difference,difference-h,difference+h,2*t.sf(abs(difference/se),df)]])
assert .25 < .39
p,q = 156/229,163/229
h = 1.96*sqrt((p*(1-p)+q*(1-q))/229)
print('90d unadjusted RD and Wald limits (pp)',*[round(100*x,2) for x in (p-q,p-q-h,p-q+h)])
# Bound any binary recoding of the five missing participants, including imputed successes.
print('maximum possible shift in RD (pp)',round(100*5/229,2))
# Center hypothetical excluded group means around each observed arm mean.
# Let treated exclusions be x mL worse, sham exclusions x mL better.
print('symmetric offset cancelling crude reduction contrast (mL)',round(2.32*229/(26+21),2))
