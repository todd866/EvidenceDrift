"""Static strip model. Unit width and elastic modulus. All lengths in mm."""
from itertools import product
from math import sqrt
from typing import NamedTuple

class Result(NamedTuple):
    thickness:float
    compliance:float
    bending:float
    axial:float
    reaction:float
    left:float
    right:float

def solve(L=24,t0=3.4,depth=20,w=1,eta=1,u=.5,x=.5,width=4,shear=True,lift=False):
    # u and x are fractions along the span. Outer face and base are fixed.
    s=u*L
    a=x*L-width/2
    b=a+width
    assert 0<=a<b<=L and 0<s<L and 0<=w<L and 0<=eta<=1
    t=t0-w*depth/(L-w)
    assert t>0
    k=eta*w/(depth+t0-t)
    def fields(z):
        d=min(width,max(0,z-a))
        # Unit patch load, then unit point load at the partition.
        return ((1-x)*z-d*(z-a-d/2)/width,1-x-d/width,
                (1-u)*z-max(0,z-s),1-u-int(z>s))
    nodes=sorted({0,a,s,b,L})
    A=B=C=0.
    eb=12/t**3
    es=2.6*1.2/t if shear else 0
    for l,h in zip(nodes,nodes[1:]):
        for j,q in ((-sqrt(.6),5/9),(0,8/9),(sqrt(.6),5/9)):
            M,V,m,v=fields((l+h+(h-l)*j)/2)
            weight=q*(h-l)/2
            A+=weight*(eb*M*M+es*V*V)
            B+=weight*(eb*M*m+es*V*v)
            C+=weight*(eb*m*m+es*v*v)
    R=k*B/(1+k*C)
    if lift:
        R=min(R,x/u,(1-x)/(1-u))
    compliance=A-2*R*B+R*R*(C+1/k) if k else A
    left=1-x-R*(1-u)
    right=x-R*u
    candidates=nodes.copy()
    for delta in (0,R):
        z=a+width*(left+delta)
        if a<z<b:
            candidates.append(z)
    moment=max(abs(M-R*m) for M,_,m,_ in map(fields,candidates))
    assert compliance>0
    return Result(t,compliance,6*moment/t**2,R/w if w else 0,R,left,right)

def ratios(trial,base,pad=0):
    c=trial.compliance/base.compliance
    load=sqrt((1+pad)/(c+pad))
    f=trial.bending/base.bending
    return c,f,load,f*load,trial.axial/base.bending*load,trial.reaction*load

def grid():
    for t0,depth,w,eta,u,x,width in product((3,3.4,3.8),(10,20),(.5,1,1.5),
            (.01,.1,1),(.25,.5,.75),(.25,.375,.5,.625,.75),(4,10)):
        trial=solve(t0=t0,depth=depth,w=w,eta=eta,u=u,x=x,width=width)
        base=solve(t0=t0,depth=depth,w=0,u=u,x=x,width=width)
        yield (t0,depth,w,eta,u,x,width),trial,base

def show(*v):
    return ' '.join(f'{x:.5f}' for x in v)

def run():
    print('depth20 t0=3.4 w=1 u=.5 patch4: eta x t compliance_ratio bending_force_ratio load_energy_ratio bending_energy_ratio axial_energy_over_base_bending support_energy_over_base_load bending_energy_pad1')
    for eta,x in product((.01,.1,1),(.25,.375,.5)):
        trial=solve(eta=eta,x=x)
        base=solve(w=0,x=x)
        print(eta,x,show(trial.thickness,*ratios(trial,base),ratios(trial,base,1)[3]))
    cases=list(grid())
    print('eta group pad N stiffer lower_force_bending lower_energy_bending stiffer_but_higher_energy_bending lower_both_stresses negative_end_reaction')
    for eta,group,pad in product((.01,.1,1),('all','centred','outside'),(0,1,10)):
        rows=[]
        for (_,_,_,e,u,x,width),trial,base in cases:
            if e!=eta or (group=='centred' and u!=x) or (group=='outside' and abs(u-x)*24<=width/2):
                continue
            c,f,_,g,h,_=ratios(trial,base,pad)
            rows.append((c<1,f<1,g<1,c<1 and g>1,max(g,h)<1,min(trial.left,trial.right)<0))
        print(eta,group,pad,len(rows),*map(sum,zip(*rows)))
    print('Euler limit vs shear included, sign disagreement at fixed energy, pad=0')
    flips=0
    released=[]
    for (t0,d,w,e,u,x,b),trial,base in cases:
        a=solve(24,t0,d,w,e,u,x,b,False)
        z=solve(24,t0,d,0,e,u,x,b,False)
        flips+=int((ratios(a,z)[3]-1)*(ratios(trial,base)[3]-1)<0)
        free=solve(24,t0,d,w,e,u,x,b,lift=True)
        if e==1:
            released.append((abs(u-x)*24>b/2,ratios(trial,base)[3],ratios(free,base)[3]))
    print(flips,len(cases))
    print('eta=1 pad=0 edge release: outside_only n bonded_lower released_lower lost gained')
    for outside in (False,True):
        rows=[(a,b) for out,a,b in released if out or not outside]
        print(outside,len(rows),sum(a<1 for a,b in rows),sum(b<1 for a,b in rows),
              sum(a<1<b for a,b in rows),sum(b<1<a for a,b in rows))
    print('released reference quarter-span, pad=0')
    print(show(*ratios(solve(x=.25,lift=True),solve(w=0,x=.25))))
if __name__=='__main__':
    run()
