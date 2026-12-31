"""van Bronswijk et al., doi:10.1016/j.jad.2020.09.135, Table 1 and §3.1."""
from math import erfc, sqrt

def fits(k, n, p):
    return 0 <= k <= n and abs(2000*k - 2*p*n) <= n

# Female, partner, employed, recurrent depression, other comorbidity.
columns = [[(36,679),(33,623),(34,642),(26,491),(24,453)],
           [(34,630),(32,593),(33,611),(22,407),(31,574)]]
for col, n, edu in zip(columns, [53,54], [(9,35,9),(13,31,10)]):
    assert sum(edu) == n
    for k,p in col:
        assert [d for d in range(1,108) if fits(k,d,p)] == [n]
assert [k for k in range(42) if fits(k,41,634)] == [26]
assert fits(48,107,449)
a,b,c,d = 48,59,26,15
chi = (a+b+c+d)*(a*d-b*c)**2 / ((a+b)*(c+d)*(a+c)*(b+d))
p = erfc(sqrt(chi/2))
assert round(chi,2) == 4.08 and round(p,2) == 0.04
print("recurrent difference (pp), chi-square, p", 100*(48/107-26/41),chi,p)
for label,x,y,reported in [('age',39.0,40.2,39.6),('WSAS',24.7,22.5,23.6),
                           ('cognitive',12.2,11.7,11.9)]:
    mean = (53*x+54*y)/107
    assert abs(mean-reported) < .1  # both inputs and output rounded
    print(label,mean)
print("coverage among 148 by recurrence",48/74,59/74)
