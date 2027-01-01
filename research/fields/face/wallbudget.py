"""Fixed outer and rear surfaces, one central partition. Lengths in mm."""
from functools import lru_cache
from math import pi,sqrt
from wallbrace import solve,ratios

L=24
T=3.4

def area(d,t,w):
    return L*t+w*(T+d-t)

@lru_cache(None)
def ref(offset,patch):
    return solve(w=0,x=.5-offset/L,width=patch)

def point(d,t,w,offset,patch,lift=False,eta=1,shift=0):
    equiv=area(d,t,w)/L
    a=solve(t0=equiv,depth=d+T-equiv,w=w,u=.5+shift/L,x=.5-offset/L,width=patch,lift=lift,eta=eta)
    assert abs(a.thickness-t)<1e-10
    return a

def evaluate(d,t,w,offset,patch,lift=False,eta=1,shift=0):
    a=point(d,t,w,offset,patch,lift,eta,shift)
    b=ref(offset,patch)
    c,_,load,g,h,_=ratios(a,b)
    # Maximum reference central bending strain before ideal pinned buckling.
    centre=ref(0,4)
    critical=pi**2*(w/(d+T-t))**2/12
    limit=critical*centre.bending*sqrt(a.compliance/centre.compliance)/a.axial
    return c,g,h,limit,load

def search(d,lift=False,eta=1,step=2,maxoff=6,patches=(4,10),cap=100,margin=1):
    best={}
    for i in range(140,340,step):
        t=i/100
        for j in range(20,201,step):
            w=j/100
            mass=area(d,t,w)/(L*T)
            if mass>=1:
                break
            c=g=h=force=0
            limit=float('inf')
            for n in range(2*maxoff+1):
                for patch in patches:
                    C,G,H,E,F=evaluate(d,t,w,n/2,patch,lift,eta)
                    c,g,h,limit=max(c,C),max(g,G),max(h,H),min(limit,E)
                    force=max(force,F)
                if max(c,g,h)>margin or force>cap:
                    break
                if n%6==0:
                    for strain in (0,.0001,.001,.003):
                        key=(n//2,strain)
                        if strain<limit and (key not in best or mass<best[key][0]):
                            best[key]=(mass,t,w,c,g,h,limit,force)
    return best

def run():
    print('gap lift eta grid_mm offset_limit strain mass_fraction t w max_compliance max_bending max_axial min_reference_buckling_strain peak_load_ratio')
    for d in (10,20):
        for lift,eta,step in [(False,1,5),(False,1,2),(True,1,2),(False,.1,2)]:
            best=search(d,lift,eta,step)
            for x in (0,3,6):
                for strain in (0,.0001,.001,.003):
                    entry=best.get((x,strain))
                    print(d,int(lift),eta,step/100,x,strain,
                          ' '.join(f'{v:.7f}' for v in entry) if entry else 'none')
    print('validation for 0.001 full stiffness, offsets each .05 mm, widths each .25 mm: gap, radius, max compliance bending axial, min buckling limit, peak load')
    for d in (10,20):
        best=search(d)
        for radius in (0,3):
            mass,t,w,*_=best[radius,.001]
            vals=[evaluate(d,t,w,i/20,j/4) for i in range(radius*20+1) for j in range(16,41)]
            print(d,radius,*[round((min if i==3 else max)(v),7) for i,v in enumerate(zip(*vals))])
    print('extra searches: gap margin cap radius mass_fraction thickness partition max compliance bending axial min limit peak load')
    for d in (10,20):
        for margin,cap in ((1,100),(.95,100),(1,1.5),(1,1.25)):
            best=search(d,patches=(4,6,8,10),cap=cap,margin=margin)
            for radius in (0,3,6):
                v=best.get((radius,.001))
                print(d,margin,cap,radius,*([round(x,7) for x in v] if v else ['none']))
    print('cap 1.5 strain .001 partial stiffness: gap eta radius mass_fraction thickness partition max compliance bending axial min limit peak load')
    for d in (10,20):
        for eta in (.1,.25,.5):
            best=search(d,eta=eta,patches=(4,6,8,10),cap=1.5)
            for radius in (0,3,6):
                v=best.get((radius,.001))
                print(d,eta,radius,*([round(x,7) for x in v] if v else ['none']))
def placement():
    print('selected quarter-stiffness designs: gap t w radius shift largest compliance bending axial lowest buckling limit peak load')
    for d,t,w,radius in [(10,3.12,.30,6),(20,2.18,.82,3),(10,3.2,.32,6),(20,2.50,.70,3)]:
        for shift in (0,.25,1):
            values=[evaluate(d,t,w,i/20,j/4,eta=.25,shift=shift)
                    for i in range(-radius*20,radius*20+1) for j in range(16,41)]
            print(d,t,w,radius,shift,*[round((min if i==3 else max)(v),7) for i,v in enumerate(zip(*values))])
def robust(d,radius):
    # Filter cheap failures first. Retain all radii passed by a design.
    best={}
    for i in range(140,340,2):
        t=i/100
        for j in range(20,201,2):
            w=j/100
            mass=area(d,t,w)/(L*T)
            if mass>=1:
                break
            if mass>=best.get(radius,(1,))[0]:
                continue
            worst=0
            for n in range(2*radius+1):
                for shift in (1,0,-1):
                    for patch in (4,10,6,8):
                        c,g,h,e,f=evaluate(d,t,w,n/2,patch,eta=.25,shift=shift)
                        worst=max(worst,c,g,h,.001/e,f/1.5)
                        if worst>1:
                            break
                    if worst>1:
                        break
                if worst>1:
                    break
                if n%6==0 and mass<best.get(n//2,(1,))[0]:
                    best[n//2]=(mass,t,w,worst)
    return best

def shifted():
    print('quarter stiffness, 1.5 cap, .001 strain, shifts 0 and +/-1: gap radius mass t w worst normalised constraint')
    for d in (10,20):
        best=robust(d,6)
        for radius in (0,3,6):
            row=best.get(radius)
            print(d,radius,*([round(x,7) for x in row] if row else ['none']))
if __name__=='__main__':
    run()
    placement()
    shifted()
