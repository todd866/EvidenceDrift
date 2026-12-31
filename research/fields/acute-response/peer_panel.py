"""NCT02946255, Satisfaction With Life. Groups brief, full, usual.
Means and standard errors in hundredths. Test raw complete sums and item averages.
"""
from math import sqrt
visits=[
([16,33,33],[
 [(231,30),(263,24),(270,2)],
 [(219,28),(214,22),(214,15)],
 [(194,37),(178,30),(174,14)],
 [(244,27),(218,22),(236,7)]]),
([16,31,27],[
 [(266,35),(267,29),(223,8)],
 [(229,33),(222,27),(197,4)],
 [(187,34),(171,28),(163,15)],
 [(245,31),(222,26),(228,5)]])]
# Closed rounding windows allow either tie convention.
def check(n,m,e,k):
    totals=[t for t in range(4*n*k+1) if abs(200*t-2*m*n*k)<=n*k]
    if not totals:return 'mean'
    # minimum unadjusted sample SE occurs on adjacent integer sums
    low=min(sqrt((t%n)*(n-t%n)/(n*n*(n-1)))/k for t in totals)
    return 'SE' if low>(e+.5)/100 else 'open'
for avg in [False,True]:
    tests=[check(n,m,e,k if avg else 1) for ns,rows in visits
           for k,row in zip([4,6,2,6],rows) for n,(m,e) in zip(ns,row)]
    print('item average' if avg else 'sum',{s:tests.count(s) for s in ['mean','SE','open']})
for ns,rows in visits:
    for row in rows[:2]:
        print('full minus usual', (row[1][0]-row[2][0])/100,
              'retention',ns[1]/41,ns[2]/46)
