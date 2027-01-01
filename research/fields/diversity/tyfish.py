"""Audit ratios and vary the net human reservoir offset, never infer it from sulfur."""
import sys
import numpy as np
from negev import curve, calibrate, BONE
from sdg import within

# Hu et al., Table 1, sulfur subset. C,N,S mass %, atomic ratios, delta34S.
ROWS = {
    'human': (43.3,15.5,.19,623,223,4.1),
    'cat': (43.7,16,.20,587,215,7.6),
    'herb1': (43.1,15.9,.18,639,235,7.2),
    'herb2': (43.6,16,.20,572,209,7.9),
    'fish1': (26,8.5,.13,385,108,5.6),
    'fish2': (39.9,12.9,.32,336,93,5.3)}
# Nitrogen, with paired carbon for layer III
HERB = {1:[3.8,4.8,6.4],2:[3.9,3.8,3.9],3:[6.6,5.2,5.1,4.4,4.2]}
C3 = [-19.2,-19.1,-19.0,-19.6,-19.1]

def screen(fish,cs,ns):
    if fish:
        return 125<=cs<=225 and 40<=ns<=80
    return 300<=cs<=900 and 100<=ns<=300

def implied(x,r,mass):
    # Implied sulfur mass % allowing half-unit rounding at printed precision.
    k=32.06/mass
    return (x-.05)*k/(r+.5),(x+.05)*k/(r-.5)

def check(row,mass=14.007):
    c,n,s,cs,ns,_=row
    ci=implied(c,cs,12.011)
    ni=implied(n,ns,mass)
    lo=max(ci[0],ni[0])
    hi=min(ci[1],ni[1])
    return lo,hi,max(lo,s-.005)<=min(hi,s+.005)

def report(c):
    print("sample / C:S and N:S pass / S% from C:S / S% from N:S / joint fit / using carbon mass for N / ratios imply C:N")
    for name,row in ROWS.items():
        lo,hi,ok=check(row)
        print(name,screen(name.startswith('fish'),*row[3:5]),*[round(a,5) for a in (*implied(row[0],row[3],12.011),*implied(row[1],row[4],14.007))],ok,check(row,12.011)[2],round(row[3]/row[4],3))
    for k,v in [('all',sum(HERB.values(),[])),('III',HERB[3]),('deer',HERB[3][:2])]:
        print(k,'n, nitrogen mean, human gap',len(v),round(np.mean(v),3),round(11.1-np.mean(v),3))
    print("herbivore sample SD",round(np.std(sum(HERB.values(),[]),ddof=1),4))
    print("III carbon and nitrogen gaps")
    for x,y in zip(C3,HERB[3]):print(round(-17.6-x,1),round(11.1-y,1))
    u,cat,h1,h2,f1,f2=[r[-1] for r in ROWS.values()]
    land=np.mean([cat,h1,h2])
    fish=np.mean([f1,f2])
    print("land / fish / human + 1",round(land,3),round(fish,2),u+1)
    print("illustrative sulfur weight at nominal means",round((land-u-1)/(land-fish),3))
    print("assumed sulfur weight / required freshwater endpoint")
    for w in [.25,.5,.75,1]:
        print(w,round((u+1-(1-w)*land)/w,3))
    # UGAMS-9682 then OZV658, OZV653, OZV661. The last is oldest by raw age in CL5.
    dates=[calibrate(c,*r) for r in [(36200,140),(38080,310),(35100,340),(31230,310)]]
    print("net offset / median BP / % within 1000 yr of north, CL7, CL6, oldest raw CL5")
    age,se,_=BONE['Tianyuan']
    for off in [0,250,500,750,1000,1500,2000]:
        p=calibrate(c,age-off,se)
        print(off,np.searchsorted(p.cumsum(),.5),*[round(100*within(x,p,1000),4) for x in dates])

if __name__=='__main__':report(curve(sys.argv[1]))
