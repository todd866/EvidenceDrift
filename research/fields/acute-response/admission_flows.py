"""Gardner et al. 1999, Tables 3 and 5. Conditional reconstructions."""
from fractions import Fraction as F
from math import ceil, sqrt

def solutions(n,a,b,stat,correction):
    # Discordance d has the same parity as the marginal difference.
    for d in range(abs(a-b),min(a+b,2*n-a-b)+1,2):
        if not d:
            continue
        x = max(abs(a-b)-correction,0)**2
        if (2*stat-1)*d <= 200*x < (2*stat+1)*d:
            lost = (d+a-b)//2
            gained = d-lost
            cells = (n-a-gained,gained,lost,a-lost)
            assert sum(cells)==n and min(cells)>=0
            yield d,cells

rows = [('positive',270,117,108,96),('negative',270,72,73,0),
        ('angry',251,71,72,0),('sad',257,155,153,2),
        ('relieved',252,179,187,102),('frightened',258,112,119,44)]
for name,*row in rows:
    for correction in (0,1):
        ans=list(solutions(*row,correction))
        print(name,correction,len(ans),ans[:1],ans[-1:])
        if correction:
            assert ans
        if name=='positive' and correction:
            assert ans==[(67,(124,29,38,79))]
assert 270-(30+9+33+189)==9
assert 67-9-(9+33)==16

# Paired t identity. d_i in [-5,5], Q=sum d_i^2, S=sum d_i.
# For a positive threshold c < 5, Q <= n*c^2+(25-c^2)*count(abs(d)>c).
n=270
delta=F(1,10)
upper_t=F(1425,1000)
q=n*delta**2*(1+F(n-1)/upper_t**2)
print('lower Q, RMS',float(q),sqrt(q/n))
for c in [0,F(1,2),1]:
    print('threshold, min exceeding',c,ceil((q-n*c*c)/(25-c*c)))
# Q <= 5*(P+M) where P,M are positive and absolute negative sums.
# M >= (Q/5-S)/2. Use upper S separately for a conservative bound.
print('min increases, decreases',ceil((q/5+n*delta)/10),ceil((q/5-n*F(12,100))/10))
