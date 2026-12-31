"""Second numerical implementation with SciPy probability routines and optimisation."""
import math
from scipy.stats import binom,norm
from scipy.optimize import minimize_scalar
from backup import fm,rectangle

mass=sum(binom.pmf(i,145,.11)*binom.pmf(j,70,.01) for i in [11,12] for j in [1,2])
assert .05357851<mass<.05357852
assert abs(float(rectangle(145,70,12,1))-binom.cdf(12,145,.11)*binom.sf(0,70,.01))<1e-12
errors=[]
for n,m in [(145,70),(150,75)]:
    for x in [2]+list(range(12,21)):
        for y in range(1,7):
            likelihood=lambda q: -binom.logpmf(x,n,q+.10)-binom.logpmf(y,m,q)
            fit=minimize_scalar(likelihood,bounds=(0,.90),method="bounded",options={"xatol":1e-14})
            assert fit.success
            q=fit.x
            se=math.sqrt((q+.10)*(.90-q)/n+q*(1-q)/m)
            errors.append(abs(norm.cdf((x/n-y/m-.10)/se)-fm(n,m,x,y)))
assert len(errors)==120 and max(errors)<1e-7
print("four cells",mass,"score comparisons",len(errors),"max discrepancy",max(errors))
