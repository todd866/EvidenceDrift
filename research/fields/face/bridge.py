"""Aggregate predictions only. Howells archive checks in archshare and linked."""
import numpy as np
from scipy.optimize import linprog
from linked import EARLY, LATE, select
from archshare import source

FACE = "size OBH OBB DKB ZYB NPH"
FRONT = FACE + " XFB FRC FRS"
PROFILE = FRONT + " BPL BNL NAR SSR PRR DKR FMR EKR"
MODELS = {"size":"size", "face":FACE, "frontal":FRONT, "profile":PROFILE}


def matrix(rows, keys):
    def col(k):
        return np.array([float(r[k]) for r in rows])
    size = np.cbrt(col("NOL")*col("XCB")*col("BBH"))
    x = np.column_stack([size if k=="size" else col(k) for k in keys.split()])
    assert np.all(np.isfinite(x)) and np.all(x>0)
    return x


def fit(x,y,z):
    center = x.mean(axis=0)
    coeff,_,rank,_ = np.linalg.lstsq(x-center,y-y.mean(axis=0),rcond=None)
    assert rank == x.shape[1]
    return y.mean(axis=0)+(z-center)@coeff


def distance(x,z):
    # Smallest maximum predictor adjustment in mm to reach a mixture.
    n = len(x)
    a = np.vstack([x.T,-x.T])
    res = linprog(np.r_[np.zeros(n),1], A_ub=np.c_[a,-np.ones(len(a))],
                  b_ub=np.r_[z,-z], A_eq=[np.r_[np.ones(n),0]], b_eq=[1], method="highs")
    if not res.success or abs(np.max(abs(res.x[:-1]@x-z))-res.fun)>1e-6:
        raise ValueError(res.message)
    return res.fun


def limits(x,y,z,tol):
    # Optimise a mean outcome without assuming a linear prediction rule.
    def optimum(sign):
        res = linprog(sign*y, A_ub=np.vstack([x.T,-x.T]), b_ub=np.r_[z,-z]+tol,
                      A_eq=[np.ones(len(x))], b_eq=[1], method="highs")
        if not res.success or np.max(abs(res.x@x-z))>tol+1e-6:
            raise ValueError(res.message)
        # Check the dual bound by taking the extreme adjusted training score.
        dual = res.ineqlin.marginals
        slope = dual[:len(z)] - dual[len(z):]
        bound = np.min(sign*y-x@slope)+z@slope-tol*np.abs(slope).sum()
        if abs(bound-res.fun)>1e-6:
            raise ValueError("dual mismatch")
        return sign*res.fun
    return np.array([optimum(1),optimum(-1)])


def gap(a):
    assert len(a)==7
    return a[:3].mean(axis=0)-a[3:].mean(axis=0)


def show(a):
    return " ".join(f"{v:.3f}" for v in np.ravel(a))


def compare(train,test,cast):
    select(test,cast)
    rows = [next(r for r in test if r["Tribe"]==name and
                 (name!="Skhul V" or cast==("CAST" in r["Origin"]))) for name in EARLY+LATE]
    assert all(r["Sex"]=="M" for r in rows)
    y,t = [np.array([[float(a[k]) for k in ("SOS","GLS")] for a in r])
           for r in (train,rows)]
    assert all(np.all(np.isfinite(v)) and np.all(v[:,0]>0) and np.all(v[:,1]>=0)
               for v in (y,t))
    groups = np.array([r["Population"] for r in train])
    print("arch training range",show([min(y[:,0]),max(y[:,0])]))
    print("Skhul cast",cast,"training",len(y),"collections",len(set(groups)),
          "observed arch midline",show(gap(t)))
    for label,keys in MODELS.items():
        x,z = matrix(train,keys),matrix(rows,keys)
        pred = fit(x,y,z)
        errors = t-pred
        dist = np.array([distance(x,v) for v in z])
        support = dist < 1e-6
        print(label,"predicted",show(gap(pred)),"remaining",show(gap(errors)),
              "inside early late",sum(support[:3]),sum(support[3:]))
        print("  distance range",show([min(dist),max(dist)]),"group mean distances",
              show([distance(x,g.mean(0)) for g in (z[:3],z[3:])]))
        if label == "frontal":
            for tol in (2,3):
                early,late = [limits(x,y[:,0],g.mean(0),tol) for g in (z[:3],z[3:])]
                print("  tolerance",tol,"early late gap",show(early),show(late),show(early-late[::-1]))
        if label in ("frontal","profile"):
            print("  remaining means early late",show(errors[:3].mean(0)),show(errors[3:].mean(0)))
            pairs = np.array([np.delete(errors[:3],i,0).mean(0)-np.delete(errors[3:],j,0).mean(0)
                              for i in range(3) for j in range(4)])
            print("  drop one each min max",show(pairs.min(0)),show(pairs.max(0)))
            cv = np.empty_like(y)
            diffs = []
            for group in sorted(set(groups)):
                h = groups==group
                cv[h] = fit(x[~h],y[~h],x[h])
                diffs.append(gap(t-fit(x[~h],y[~h],z)))
            print("  omit collection min max",show(np.min(diffs,0)),show(np.max(diffs,0)))
            print("  held collection pooled RMSE",show(np.mean((y-cv)**2,0)**0.5))
            # Midline is part of the brow. Conditional prediction is descriptive.
            conditional = fit(np.c_[x,y[:,1]],y[:,0],np.c_[z,t[:,1]])
            print("  remaining arch with measured midline",show(gap(t[:,0]-conditional)))


if __name__=="__main__":
    main = [r for r in source("Howell",True) if r["Sex"]=="M"]
    test = list(source("HowellTest",True))
    for cast in (False,True):
        compare(main,test,cast)
