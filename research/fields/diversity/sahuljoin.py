"""One wet cell must serve both sides of the Buru to Seram departure."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from sahultransfer import chart, routes, coast_distance


def from_coast(wet,s,coast):
    # Reverse the last dry-to-wet edge from each feasible landing.
    costs=coast_distance(np.where(coast,0.,np.inf),s)
    starts=wet & np.isfinite(costs)
    if not starts.any():
        return np.full(wet.shape,np.inf)
    return routes(wet,s,starts,costs)


def feasible(a,b,max_a,max_b):
    return (a<=max_a) & (b<=max_b)


def count_dates(a,b,km_day,cap):
    # Always choose March 7 for the second launch. The fixed Seram
    # distance allowance can be used between March 9 and September 1.
    starts=[]
    for days in (3,2,1,0):
        first=a<=days*km_day
        second=b<=cap
        starts.append((first.any() and second.any(),
                       int(feasible(a,b,days*km_day,cap).sum())))
    return (4*sum(int(x) for x,_ in starts),4*sum(n>0 for _,n in starts),
            [int(n) for _,n in starts])


def terrain(z,s,dist,interior,h,radius):
    wet=z<=h
    labels,_=ndi.label(~wet)
    buru,seram=[labels[i] for i in interior]
    assert buru and seram and buru!=seram
    edge=~ndi.binary_erosion(~wet)
    disks=[wet & (d<=radius) for d in dist]
    def distance(disk):
        return coast_distance(routes(wet,s,disk,np.zeros_like(z)),s)
    return wet,disks[1],edge & (labels==buru),edge & (labels==seram),distance(disks[0]),distance(disks[2])


def robust(middle,ok,s,r):
    # Every alternative grid centre within r, including outside the disk,
    # must work. Pad the bounding box with one ring of failures.
    i,j=np.where(middle)
    m=np.zeros((np.ptp(i)+3,np.ptp(j)+3),bool)
    m[i-i.min()+1,j-j.min()+1]=ok
    return int(np.count_nonzero(ndi.distance_transform_edt(m,sampling=s)>r))


def report(path):
    for factor in (1,2):
        args=chart(path,factor)
        for h,radius in [(-75,10),(-85,10),(-75,5),(-75,15)]:
            wet,middle,buru,seram,out,back=terrain(*args,h,radius)
            s=args[1]
            print("arcsec level radius wet_cells",factor*15,h,radius,int(middle.sum()),flush=True)
            # Reverse search from every Seram shore reachable from the
            # final disk with this transfer allowance.
            caps=(180,200,220,260)
            if factor==1 and h==-75 and radius==10:
                caps=(180,195,198,200,202,205,210,220,260)
            to_seram=[from_coast(wet,s,seram & (back<=cap))[middle] for cap in caps]
            for speed in (.35,.45,.55,.65):
                a=from_coast(wet,s,buru & (out<=speed*3*86.4))[middle]
                print("speed",speed,"Buru_min_km",f"{a.min():.2f}")
                for cap,b in zip(caps,to_seram):
                    limit=speed*2*86.4
                    ok=b<=limit
                    v=a[ok].min(initial=np.inf)
                    split,joined,counts=count_dates(a,b,20,limit)
                    good=feasible(a,b,60,limit)
                    print(cap,int(ok.sum()),f"{v:.2f}",split,joined,*counts,int((a<=60).sum()),
                          *(robust(middle,good,s,r) for r in (1,2)))


if __name__=="__main__":
    report(Path(sys.argv[1]))
