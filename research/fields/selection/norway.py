"""Smith et al. 10.1017/S003329172500025X, publisher Table 2 and Participants.
Each pair is count, percentage in tenths. Allow ties at either rounding boundary.
"""
def bases(cell, cap):
    k, p = cell
    return {n for n in range(k, cap+1) if abs(2000*k-2*p*n) <= n}

# Intervention composite, any benefit, then same for usual care.
rows = [
    ((123,255),(294,610),(60,268),(125,558)),
    ((164,340),(260,539),(65,291),(122,547)),
    ((136,284),(311,649),(49,221),(155,698)),
    ((128,268),(332,696),(47,213),(159,719)),
    ((150,315),(311,635),(59,268),(142,645)),
]
for year,(a,b,c,d) in enumerate(rows,2018):
    print(year,"composite gap pp", (a[1]-c[1])/10)
    for cap,x,y in [(508,a,b),(230,c,d)]:
        u,v = bases(x,cap),bases(y,cap)
        same = u & v
        print(cap, sorted(u),sorted(v),"same-base residual",
              [(n,n-x[0]-y[0]) for n in sorted(same)])
print("six-month bases", bases((170,624),508),bases((98,450),230))
