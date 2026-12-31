"""PETRUSHKA, JAMA Table 2 and switch counts. Tool minus usual care."""
from fractions import Fraction as F
from math import sqrt

def completions(a, b, n, m, N, M):
    return {(x,y): F(a+x,N)-F(b+y,M)
            for x in range(N-n+1) for y in range(M-m+1)}

def check(label, a, b, n=241, m=252, N=253, M=267):
    grid = completions(a,b,n,m,N,M)
    rd = a/n-b/m
    se = sqrt(a*(n-a)/n**3 + b*(m-b)/m**3)
    print(label, "raw pp, approximate Wald CI, completion range",
          [round(100*v, 3) for v in (rd,rd-1.96*se,rd+1.96*se,
                                     min(grid.values()),max(grid.values()))])
    return grid

if __name__ == "__main__":
    primary = check("original drug stopped",41,69)
    switch = check("switched",15,27)
    residual = check("stopped without switch",41-15,69-27)
    assert max(residual.values()) < 0 < max(switch.values())
    assert [k for k,v in primary.items() if v <= F(-15,100)] == [(0,15)]
    print("observed switch share",float((F(15,241)-F(27,252))/(F(41,241)-F(69,252))))
    all_random = check("hypothetical randomized",41,69,N=271,M=269)
    assert [k for k,v in all_random.items() if v >= 0] == [(29,0),(30,0),(30,1)]
    later = check("week 24",77,97,224,240)
    assert min(later.values()) < 0 < max(later.values())
    # Contrast reversal requires reversing the order of the CI endpoints.
    for d,lo,hi in [(-165,-536,205),(428,20,837)]:
        assert abs(2*d-lo-hi) <= 1
        print("reversed VAS", -d/100,-hi/100,-lo/100)
