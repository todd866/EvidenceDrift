"""Aggregate table audit. The two score scenarios are constructed, never observed."""
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET
import sys

# Table 1 GIOG. Neither, pre only, post only, both.
GROUP = (1048,34,182,228)
POOR = (323,14,66,129)

# Counterexample. Groups below are selected to match rounded summary statistics.
SCORES = (24,277,770,780)  # thousandths
SIZE = (1637,1559,1542,1532)
EVENT = (115,601,780,971)
NEG = (860,600,400,237)
POS = (110,296,429,571)
KNOWN_EVENTS = (115,328,443,565)
WORLDS = {"A":(30,80,130,160), "B":(100,180,75,45)}


def auc(n,y):
    """Bins ordered by score, ties give half credit."""
    if len(n)!=len(y) or any(not 0<=a<=b for b,a in zip(n,y)):
        raise ValueError("invalid cells")
    wins = lower = 0
    for size,events in zip(n,y):
        wins += events*(2*lower+size-events)
        lower += size-events
    return F(wins,2*sum(y)*lower)


def partition(label):
    new = WORLDS[label]
    return tuple((n,p,s-n-p,k,z-k,y-z) for n,p,s,k,z,y in
                 zip(NEG,POS,SIZE,new,KNOWN_EVENTS,EVENT,strict=True))


def benefit(n,y,threshold=F(1,4)):
    """Net benefit relative to flagging none on the stated endpoint."""
    if not 0<threshold<1:
        raise ValueError("threshold")
    tp=fp=0
    for score,size,cases in zip(SCORES,n,y,strict=True):
        if F(score,1000)>=threshold:
            tp += cases
            fp += size-cases
    return (tp-fp*threshold/(1-threshold))/sum(n)


def summaries():
    import numpy as np
    from scipy.optimize import root
    from scipy.special import logit, expit
    p = np.array(SCORES)/1000
    design = np.array([np.ones(len(p)),logit(p)])
    fit = root(lambda b:design@(EVENT-SIZE*expit(b@design)),[0,1])
    if not fit.success or max(abs(fit.fun))>1e-6:
        raise ArithmeticError("calibration fit")
    brier = sum(EVENT*(1-p)**2+(np.array(SIZE)-EVENT)*p**2)/sum(SIZE)
    return (float(auc(SIZE,EVENT)),*fit.x,brier)


def italian():
    """All mobility counts giving the same three pairwise tables."""
    for x in range(229):
        cells = 194+x,143-x,195-x,x
        if all(0<=v<=n for v,n in zip(cells,GROUP)):
            yield cells


def verify_italy(path):
    doc = ET.parse(path)
    table = next(doc.iter("table-wrap"))
    rows = [[" ".join("".join(c.itertext()).split()) for c in r] for r in table.iter("tr")]
    assert tuple(int(v.split("N = ")[1].split()[0]) for v in rows[0][1:5])==GROUP
    cas, = [r for r in rows if r[0].startswith("CAS") and "discharge" in r[0]]
    assert tuple(int(v.split()[0]) for v in cas[1:5])==POOR


if __name__=="__main__":
    if len(sys.argv)>1:
        verify_italy(Path(sys.argv[1]))
    print("GIOG pre-only predictor",float(auc((1230,262),(182,228))))
    print("Synthetic full cohort",summaries())
    for name,y in WORLDS.items():
        print(name,float(auc(NEG,y)),float(benefit(NEG,y)))
