"""Calendar age comparisons, years before 1950. No stratigraphic pooling."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np

SHA = "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e"
# Zilhao et al. 2024, Boker Tachtit discussion. Last sample below tools.
CHAR = {"7736": (41828,391), "7739": (43972,610), "7741": (44314,634),
        "7740": (46095,808)}
# Hajdinjak et al. 2021 Table S1.1 and rounded hubtools.txt distances
BONE = {"CC7-335": (42450,510,1580), "BB7-240": (41850,480,1580),
        "Ust-Ishim": (41400,950,4068), "CC7-2289": (40600,420,1580),
        "AA7-738": (39750,380,1580), "Tianyuan": (34430,510,7179)}

def curve(path):
    assert sha256(Path(path).read_bytes()).hexdigest() == SHA
    t,mu,s = np.loadtxt(path, delimiter=",", usecols=(0,1,2))[::-1].T
    assert np.all(np.diff(t)>0)
    y = np.arange(55001)
    return np.interp(y,t,mu), np.interp(y,t,s)

def calibrate(c,age,error):
    mu,s=c
    v=s*s+error**2
    w=np.exp(-0.5*(age-mu)**2/v)/np.sqrt(v)
    return w/w.sum()

def compare(source,target,delay):
    """P(source age >= target age + delay), independent and all-coupling bounds."""
    if delay>=len(source):
        return 0.,0.,0.
    # At any cutoff k compare mass with age <= k for shifted target and source.
    ft=np.pad(target.cumsum(),(delay,0))[:len(source)]
    fs=source.cumsum()
    low=max(0.,(ft-np.r_[0.,fs[:-1]]).max())
    high=1-max(0.,(fs-ft).max())
    return float((source*ft).sum()),float(low),float(high)

def report(c):
    dist={k:calibrate(c,*v[:2]) for k,v in (CHAR | BONE).items()}
    print("sample / mean / equal-tail 95.4% / median")
    for k,p in dist.items():
        a,m,b=np.searchsorted(p.cumsum(),[.023,.5,.977])
        print(k,round((p*np.arange(len(p))).sum()),a,b,m)
    print("charcoal / bone / strict priority / 100 km / 50 km / 25 km per generation")
    print("independent [lower,upper] over couplings, percent")
    for i in CHAR:
        for j,(_,_,km) in BONE.items():
            cells=[]
            for lag in (1,(km+3)//4,(km+1)//2,km):
                p,l,h=compare(dist[i],dist[j],lag)
                cells.append(f"{100*p:.2f} [{100*l:.2f},{100*h:.2f}]")
            print(i,j,*cells)
    s=dist["7736"].cumsum()
    t=np.pad(dist["CC7-335"].cumsum(),(790,0))[:len(s)]
    k=int(np.argmax(s-t))
    print("cutoff / source older / destination young enough",k,round(1-s[k],7),round(t[k],7))
    print("7736 priority / independent dates / extra age of charcoal in calendar years")
    for lag in (-500,0,500,1000):
        vals=[]
        for j in BONE:
            x,y=dist['7736'],dist[j]
            p=compare(x,y,1+lag)[0] if lag>=0 else 1-compare(y,x,-lag)[0]
            vals.append(f"{j} {100*p:.2f}")
        print(lag,*vals)

if __name__=="__main__":
    report(curve(sys.argv[1]))
