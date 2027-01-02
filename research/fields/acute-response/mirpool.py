"""Sensitivity analysis using published AUCs, with approximate SEs from Figure 2 / Table 1."""
from math import sqrt

# Values manually transcribed in thousandths. For Song and Talaat take CI
# half-widths from Fig 2A (Table 1 endpoints are asymmetric or exceed 1).
# Zuberi only appears in the plot. Positions are in figure order.
panels = {
    "21": dict(Pan=(704,606,802), Mahmoud=(915,843,987), Song=(826,770,880),
               Kim=(585,444,725), Talaat=(990,980,1000)),
    "200a": dict(Zuberi=(810,700,920), Marton=(845,748,942),
                 Zhang=(806,674,938), Meng=(914,873,955)),
    "200b": dict(Marton=(822,719,925), Pan=(868,807,929),
                 Zhang=(862,746,979), Meng=(815,748,882)),
    "200c": dict(Zuberi=(830,740,930), Marton=(861,776,947), Kumar=(782,627,936),
                 Meng=(655,559,751), Kim=(802,698,906))
}

def fit(panel,method):
    y = [v/1000 for v,l,h in panel.values()]
    var = [((h-l)/3920)**2 for v,l,h in panel.values()]
    def moments(t):
        w = [1/(v+t) for v in var]
        sw = sum(w)
        mean = sum(x*a for x,a in zip(y,w))/sw
        q = sum(a*(x-mean)**2 for x,a in zip(y,w))
        c = sw-sum(a*a for a in w)/sw
        score = sum(a*a*(x-mean)**2 for x,a in zip(y,w))-c
        return mean,1/sqrt(sw),q,c,score
    _,_,q,c,score = moments(0)
    t = max(0,(q-len(y)+1)/c)
    if method=="REML":
        t = 0
        if score>0:
            low,high = 0,1
            for _ in range(70):
                mid = (low+high)/2
                if moments(mid)[4]>0:
                    low = mid
                else:
                    high = mid
            t = high
    mean,se,*_ = moments(t)
    return tuple(round(x,4) for x in (mean,mean-1.96*se,mean+1.96*se))

def run(name,panel):
    print(name,len(panel),fit(panel,"DL"),fit(panel,"REML"))
for name,panel in panels.items():
    run(name,panel)
    remaining = {k:v for k,v in panel.items() if k not in ("Kim","Meng")}
    run("excluding lesion comparisons",remaining)
    if name=="21":
        remaining["Pan"]=(740,606,802)  # fix the point only, preserve original CI width
        run("also update Pan",remaining)
        run("also set Song aside",{k:v for k,v in remaining.items() if k!="Song"})
    else:
        print("also set aside Zhang or unlisted Zuberi",
              len(set(remaining)-{"Zhang","Zuberi"}))

# Song Table IV and Table II. Values in thousandths. Nearest-rounding
# compatibility requires weighted totals to differ by at most 86.
splits = {
    "age": [(49,642,2109),(37,651,2012)],
    "menopause": [(65,640,2113),(21,654,2010)],
    "size": [(51,638,2120),(35,657,2009)],
    "histology": [(38,653,2004),(25,648,2012),(17,633,2110),(6,625,2142)],
    "grade": [(26,651,2057),(32,642,2108),(28,627,2139)],
    "nodes": [(49,593,1614),(37,725,2786)],
    "stage": [(34,602,1623),(52,714,2657)]
}
for i,reported in [(1,645),(2,2105)]:
    for label,rows in splits.items():
        assert sum(r[0] for r in rows)==86
        total = sum(r[0]*r[i] for r in rows)
        print(i,label,total/86000,abs(total-86*reported)<=86)

# Perturb rounded moments by half the last unit, then work in units of 1/2000.
for c,delta,spread1,spread2 in [(1956,1782,463,313),(714,714,35,47)]:
    m = spread1**2+spread2**2+(abs(c-delta)+2)**2
    print("lower bound on strict-win fraction",1-m/c**2)
    print("at most",7396*m//c**2,"ties or losses out of 7396")

# Sensitivity to the presence of an individual study after exclusions.
for name,panel in panels.items():
    keep = {k:v for k,v in panel.items() if k not in ("Meng","Kim")}
    for k in keep:
        print(name,"leave out",k,fit({j:v for j,v in keep.items() if j!=k},"REML")[0])
