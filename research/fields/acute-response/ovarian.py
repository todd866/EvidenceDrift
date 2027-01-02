"""Exact checks of the transcribed percentages in IUBMB Life, DOI 10.1002/iub.2153, Table 3."""
from fractions import Fraction as F

rows = {
    "RP5-837J1.2": "97.3 94.6 93.2 98.8 96",
    "miR-361-3p": "83.5 70.1 67.3 85.4 76",
    "PELI3": "88.6 79.3 75.5 90.2 83",
    "combined": "100 77 75 100 88",
    "CA125": "90.5 93.1 90.5 93.1 92",
    "CEA": "85.7 79.3 75 88.5 82",
    "CA125:CEA": "95.2 96.6 95.2 96.6 96",
}

def interval(s):
    delta = F(1,20) if "." in s else F(1,2)
    return max(0,(F(s)-delta)/100), min(1,(F(s)+delta)/100)

def odds(x):
    return x / (1-x)

def bounds(a,b):
    return tuple(odds(x)*odds(y) for x,y in zip(a,b))

def fits(n,d,band):
    lo,hi = band
    return d>0 and lo.numerator*d <= n*lo.denominator and n*hi.denominator <= d*hi.numerator

def candidates(bands):
    se,sp,ppv,npv,acc = bands
    counts = lambda b: [(n,k) for n in range(1,138) for k in range(n+1) if fits(k,n,b)]
    controls = counts(sp)
    for p,tp in counts(se):
        for n,tn in controls:
            if p+n>137:
                continue
            if fits(tp,tp+n-tn,ppv) and fits(tn,tn+p-tp,npv) and fits(tp+tn,p+n,acc):
                yield p,n,tp,tn

for name,row in rows.items():
    bands = list(map(interval,row.split()))
    if all(hi<1 for _,hi in bands[:4]):
        a,b = bounds(*bands[:2]),bounds(*bands[2:4])
        print(name,*(tuple(round(float(x),3) for x in r) for r in (a,b)),
              "disjoint",max(a[0],b[0])>min(a[1],b[1]))
        if name=="RP5-837J1.2":
            implied = [a[i]/odds(bands[2][1-i]) for i in (0,1)]
            print("implied NPV %", [float(100*x/(1+x)) for x in implied])
    hits = list(candidates(bands))
    print(name,len(hits),hits[:5], [x for x in hits if x[0]==50])
