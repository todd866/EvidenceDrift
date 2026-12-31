"""Reconstruct the positive-cell binary forest rows in PMC8784368 Figs 5–7."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import t, chi2


def pool(rs):
    a,b,c,d = np.array([r[3:] for r in rs],float).T
    if len(a)<2 or not ((a>0)&(c>0)&(b>a)&(d>c)).all():
        raise ValueError("requires at least two positive-cell tables")
    y = np.log((a/b)/(c/d))
    v = 1/a-1/b+1/c-1/d
    df = len(y)-1
    initial = np.var(y)
    w = 1/(initial+v)
    tau2 = initial*np.sum(w*(y-np.average(y,weights=w))**2)/df
    w = 1/(tau2+v)
    m = np.average(y,weights=w)
    se = np.sqrt(np.average((y-m)**2,weights=w)/df)
    if not se:
        raise ValueError("degenerate Knapp-Hartung interval")
    q = t.ppf(.975,df)
    mh = np.log(np.sum(a*d/(b+d))/np.sum(c*b/(b+d)))
    return (*np.exp([m,m-q*se,m+q*se]),tau2,2*t.sf(abs(m/se),df),
            chi2.sf(np.sum((y-mh)**2/v),df),int(b.sum()),int(d.sum()))


def scenarios(rows):
    yr = [r for r in rows if r[0]=="year"]
    de = [r for r in rows if r[0]=="delirium"]
    shared = [r for r in yr if r[2]=="32"]
    x,y = shared
    if x[5:]!=y[5:]:
        raise ValueError("control totals differ")
    merged = [r for r in yr if r not in shared]+[
        ["year","combined","32",int(x[3])+int(y[3]),int(x[4])+int(y[4]),*x[5:]]]
    historical = set(range(32,42))|{43,46,47,50,51,52}
    integrated = {"Baroni-ICM","Adunsky","Duaso","Folbert16","Kusen","Neuerburg","Reguant","Stenqvist"}
    consult = {"Baroni-GCS","Deschodt11","Leung"}
    return {"year":yr,"integrated":[r for r in yr if r[1] in integrated],
            "consult":[r for r in yr if r[1] in consult],
            "ward":[r for r in yr if r[1] not in integrated|consult],
            "readmit":[r for r in rows if r[0]=="readmission"],
            "once":merged,
            "historical":[r for r in merged if int(r[2]) in historical],
            "other":[r for r in merged if int(r[2]) not in historical],
            "delirium":[r for r in de if r[1]!="Kusen"],
            "all":de,"randomised":[r for r in de if 16<=int(r[2])<=25]}


def leave_one(rs):
    return {r[1]:pool(rs[:i]+rs[i+1:]) for i,r in enumerate(rs)}


def detection(rs, count):
    """Hypothetical counts at fixed control n, with binomial variance refitted."""
    if type(count)!=int or not 3<=count<154:
        raise ValueError("assume 3 recorded events are genuine")
    original, = [r for r in rs if r[1]=="Kusen"]
    if list(map(int,original[3:])) != [22,168,3,154]:
        raise ValueError("expected delirium endpoint")
    return pool([r[:5]+[count,154] if r==original else r for r in rs])


def load():
    with Path(__file__).with_name("forest.csv").open() as f:
        return list(csv.reader(f))[1:]


if __name__=="__main__":
    for name,rs in scenarios(load()).items():
        print(name,len(rs),np.round(pool(rs),5))
