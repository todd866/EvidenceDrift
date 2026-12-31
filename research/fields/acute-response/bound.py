"""Sharp raw-score check for Knekt 2013, Cochrane analysis 9.4.2."""
from statistics import mean, stdev
from fractions import Fraction as F

# Minimum squared sum for n integer totals with fixed sum s.
def balanced(n, s):
    a, r = divmod(s, n)
    return [a] * (n-r) + [a+1] * r

n = 115
for k in (6, 7):
    # To minimize variance put all k low values at 9, then balance the rest.
    # Moving one point from a high score to a low score below 9 lowers SSE.
    rows = [[9]*k + balanced(n-k, s-9*k) for s in range(1444, 1455)]
    v, x = min((F(n*sum(t*t for t in row)-sum(row)**2, n*(n-1)), row)
               for row in rows)
    print(k, mean(x), stdev(x))
    assert (v <= F(19, 20)**2) == (k == 6)
    if k == 6:
        assert round(mean(x), 1) == 12.6 and round(stdev(x), 1) == .9

# For arbitrary real scores below 10, just those residuals use at least
# (12.55 - 10)^2 each out of a total at most 114 * 0.95^2.
assert 114*19**2 // 51**2 == 15
