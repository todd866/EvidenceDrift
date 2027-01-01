"""Compatibility of fitted frontal fracture curves, on the printed force scale."""
from math import exp
import sys
import pymupdf
import numpy as np
from scipy.optimize import linprog
from browcurve import chart, read


def curves(path):
    read(path)  # verifies edition and mechanical row count
    with pymupdf.open(path) as pdf:
        _,combined,_ = chart(pdf[113])
        paths = pdf[128].get_drawings()
        top,right,bottom,left = [x['rect'] for x in paths[:4]]
        lines = [combined]
        for legend in paths[-2:]:
            points = []
            for item in paths:
                r = item['rect']
                if (item['color']==legend['color'] and item['width']==legend['width']
                        and 7<r.width<9 and r.x1<=right.x0+.01):
                    points.append((4000*(r.x1-left.x0)/(right.x0-left.x0),
                                   (bottom.y0-r.y0)/(bottom.y0-top.y0)))
            lines.append(points)
    grid = np.arange(100,4001,100)
    out = []
    for line in lines:
        x,y = np.array(line).T
        if len(x)!=40 or np.max(abs(x-grid))>6:
            raise ValueError("Check plotting grid")
        out.append(np.interp(grid,np.r_[0,x],np.r_[0,y]))
    return grid,*out


def reconcile(values):
    # Minimum max absolute probability change, common across all three curves.
    n = len(values[0])
    size = 4*n+1
    eq,ub,rhs = [],[],[]
    for i in range(n):
        row = np.zeros(size)
        row[i::n][:4] = [28,-11,-11,-6]
        eq.append(row)
    for k in range(4):
        for i in range(n):
            j = k*n+i
            if i:
                row = np.zeros(size)
                row[j-1:j+1] = [1,-1]
                ub.append(row)
                rhs.append(0)
            if k<3:
                for sign in (-1,1):
                    row = np.zeros(size)
                    row[j],row[-1] = sign,-1
                    ub.append(row)
                    rhs.append(sign*values[k][i])
    res = linprog(np.r_[np.zeros(size-1),1],ub,rhs,eq,np.zeros(n),bounds=(0,1))
    if not res.success:
        raise ValueError(res.message)
    return res.fun,res.x[:-1].reshape(4,n)


def report(path):
    x,c,a,b = curves(path)
    print("N, overlap %, no overlap %, combined %, minimum combined %, implied remainder %")
    floor = 11*(a+b)/28
    for i in [9,19,24,25,29,39]:
        print(x[i],*(f"{100*v[i]:.3f}" for v in [a,b,c,floor,(c-floor)*28/6]))
    print("interpolated medians N",*(round(np.interp(.5,v,x),1) for v in [a,b,c]))
    for name,p in [('graph',c),('Table9',np.array([1-exp(-(.00033*t)**1.79) for t in x]))]:
        gap = floor-p
        loss,_ = reconcile([p,a,b])
        print(name,"points below floor",sum(gap>0),"max pp, N, min common change pp",
              round(max(gap)*100,4),x[np.argmax(gap)],round(loss*100,4))


if __name__ == "__main__":
    report(sys.argv[1])
