"""PMC3132151 and PMC4278177. Unadjusted aggregate checks only."""
from scipy.stats import fisher_exact,chi2_contingency
from fractions import Fraction as F
from itertools import product
from math import sqrt
def possible(a,p,n):
    return [i for i in range(a,n+1) if abs(200*a-2*p*i)<=i]
for a,p,b,q in [(14,23,22,41),(23,46,22,50)]:
    for n,m in product(possible(a,p,77),possible(b,q,73)):
        row=[[a,n-a],[b,m-b]]
        x,P=chi2_contingency(row,correction=False)[:2]
        print('change CTI/control',n,m,'chi2,p,Fisher',x,P,fisher_exact(row).pvalue)
print('late Fisher',fisher_exact([[3,55],[11,48]]))
# Mean estimator variance given count total t in n people, k positive.
# Equalise positive counts to adjacent integers to minimise sum of squares.
def minvar(t,n,k):
    a,b=divmod(t,k)
    squares=(k-b)*a*a+b*(a+1)**2
    return F(n*squares-t*t,n*n*(n-1))
for n,m,k in [(58,59,31),(77,73,64)]:
    # At most 31 positive completers plus 33 others in all-randomised scenario.
    # Relax constraints on follow-up time and allocation to give an upper bound.
    delta=F(2403,m)-F(1812,n)
    v,i,j=min((minvar(1812,n,i)+minvar(2403,m,j),i,j)
              for i in range(3,min(k-10,n+1)) for j in range(11,min(k-i,m)+1))
    print(n,m,'positive counts',i,j,'gap',float(delta),'min SE',sqrt(v),
          'max Welch t',float(delta)/sqrt(v),'Poisson SE',sqrt(1812/n**2+2403/m**2))
    assert delta*delta < (1 if k==31 else F(9,5)**2)*v
    # At most 31 positive completers, others capped by incomplete cases per arm.
    assert max(3,i-(n-58))+max(11,j-(m-59))<=31
