"""Lidz et al. 1998 Tables 1 and 3. Integer percentages in tenths."""
from math import sqrt, ceil
from scipy.stats import t

rows = dict(race=(376,708,526,376,708,526), female=(489,485,487,496,629,538),
            social=(820,660,734,820,659,709), legal=(338,306,333,359,278,333),
            schizophrenia=(173,172,172,179,212,189), affective=(591,354,485,615,231,497),
            substance=(679,261,490,679,260,434))
def fits(k,n,p):
    return (2*p-1)*n <= 2000*k < (2*p+1)*n

def candidates(size,p,check):
    return [(n,k) for n in range(1,size+1) for k in range(n+1) if check(k,n,p)]

def possibilities(sizes, rates, check=fits):
    a,b,c = rates
    return [(n+m,n,k,m,j) for n,k in candidates(sizes[0],a,check)
            for m,j in candidates(sizes[1],b,check) if check(k+j,n+m,c)]

for name, row in rows.items():
    full = possibilities((237,196),row[:3])
    sub = possibilities((117,54),row[3:])
    print(name, max(full,default=None), max(sub,default=None))

# Absolute standardized coefficients and absolute t. Give every input
# the rounding endpoint most favourable to the published t.
for name,b,u in [('force',402,559),('negative',294,407),('race',188,319),('positive',13,21)]:
    upper = (b+.5)/1000
    lower = (u-.5)/100
    cap = upper*sqrt(157/.5665)
    min_df = ceil(lower**2*.5665/upper**2)
    print(name,'cap',round(cap,5),'minimum df',min_df,'two-sided',t.sf(u/100,157)*2)
    assert (cap<lower)==(name=='race')
print('adjusted R2 alternative',.1885*sqrt(161/.5665))

# Broader sensitivity including truncation or a tie rounded either way.
def relaxed(k,n,p):
    return abs(1000*k-p*n) <= n
for name,row in rows.items():
    sub = possibilities((117,54),row[3:],relaxed)
    print('relaxed',name,max(sub,default=None))
