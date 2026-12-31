"""Table 5, J Am Psychiatr Nurses Assoc 2014, p.323. No patient records."""
from scipy.stats import fisher_exact,chi2_contingency,ttest_ind_from_stats
from itertools import product
from math import sqrt
def binary(a,n,b,m):
    table=[[a,n-a],[b,m-b]]
    return (a*m/(n*b),fisher_exact(table).pvalue,
            chi2_contingency(table,correction=False).pvalue)
for name,x in [('any',(10,18,4,17)),('psychiatric',(9,18,4,17))]:
    print(name,'RR, Fisher, Pearson',binary(*x))
rows=[binary(10+i,20,4+j,20) for i,j in product(range(3),range(4))]
print('all completions',[(min(t),max(t)) for t in zip(*rows)],'Fisher <.05',sum(t[1]<.05 for t in rows))
for n,m in [(18,17),(20,20)]:
    print(n,m,'illustrative pooled and Welch',[
        ttest_ind_from_stats(.90,1.11,n,.25,.55,m,equal_var=e).pvalue
        for e in [True,False]])
# Count summaries: participants with events, mean and sample SD in hundredths.
# Enumerate possible sum and sum-of-squares pairs with exactly k positives.
def feasible(k,mean,sd,n):
    totals=[s for s in range(k,1+n) if abs(200*s-2*mean*n)<=n]
    # All tested means below one. Starting at k enforces positive count >=1.
    states={(0,0)}
    for _ in range(k):
        states={(t+x,q+x*x) for t,q in states for x in range(1,n-t+1)}
    return [(t,q) for t,q in states if t in totals and
            (2*sd-1)**2*n*(n-1)<=40000*(n*q-t*t)<=(2*sd+1)**2*n*(n-1)]
for name,arm,n,k,mean,sd in [
    ('any','program',18,10,90,111),('any','control',17,4,25,55),
    ('psych','program',18,9,65,92),('psych','control',17,4,25,75),
    ('medical','program',18,4,20,41),('substance','program',18,1,5,22),
    ('ED','program',18,5,40,94),('ED','control',17,6,45,82)]:
    print(name,arm,'observed and randomized',feasible(k,mean,sd,n),feasible(k,mean,sd,20))
