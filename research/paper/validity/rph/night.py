"""Compare aggregate reports. No physician or patient records."""
from decimal import Decimal as D
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

# Percentage points as printed. RD, lower, upper, confidence level, p.
PAPER = {
    "Under-triage": ("-7","-13","-0.8","95","0.02"),
    "Over-triage": ("-3","-6","1","95","0.14"),
    "Mortality and Hospital Readmission": ("-0.4","-5","4","95","0.87"),
}
REGISTRY = {
    "Under-triage": ("-7","-13","-0.8","97.5","0.02"),
    "Over-triage": ("3","0","6","95","0.14"),
    "Mortality and Hospital Readmission": ("1","0","7","95","0.87"),
}
COUNTS = {
    "Under-triage": {"Total number of severely injured patients": (819,919),
                     "Transferred severely injured patients": (417,392),
                     "Not transferred severely injured patients": (402,527)},
    "Over-triage": {"Transferred patients with minor injuries (over-triaged)": (1038,1132),
                    "Transferred patients with severe injuries": (417,392),
                    "Total number of transferred patients": (1455,1524)},
    "Mortality and Hospital Readmission": {"Composite outcome present": (516,584),
                                          "Composite outcome absent": (303,335),
                                          "Total number of severely injured patients": (819,919)},
}


def check_record(record):
    """Fail on changed estimates or table semantics. Re-audit a later release."""
    protocol = record["protocolSection"]
    if protocol["identificationModule"]["nctId"] != "NCT06063434":
        raise ValueError("wrong trial")
    outcomes = record["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    ms = {m["title"]:m for m in outcomes}
    if len(ms) != len(outcomes) or set(ms) != set(PAPER)|{"Functional Dependence"}:
        raise ValueError("outcome list changed")
    f = ms["Functional Dependence"]
    if f["reportingStatus"] != "NOT_POSTED" or f.get("anticipatedPostingDate") != "2026-12":
        raise ValueError("review functional dependence update")
    for key, expected in REGISTRY.items():
        m = ms[key]
        arms = {g["title"]:g["id"] for g in m["groups"]}
        observed = {}
        for c in m["classes"]:
            category, = c["categories"]
            values = {v["groupId"]:int(v["value"]) for v in category["measurements"]}
            observed[c["title"]] = tuple(values[arms[k]] for k in ("Night Shift","Usual Education"))
        a, = m["analyses"]
        fields = ("paramValue","ciLowerLimit","ciUpperLimit","ciPctValue","pValue")
        if (a["paramType"] != "Risk Difference (RD)" or observed != COUNTS[key]
                or len(observed) != len(m["classes"]) or tuple(a[k] for k in fields) != expected):
            raise ValueError(key)
    return protocol["statusModule"]["lastUpdatePostDateStruct"]["date"]


def relation(x,y):
    """Rounded bins under nearest rounding. Endpoint ties deliberately ambiguous."""
    a,b = D(x),D(y)
    width = sum(D(1).scaleb(z.as_tuple().exponent) for z in (a,b))/2
    return "apart" if abs(a-b)>width else "tie only" if abs(a-b)==width else "overlap"


def reconcile(p,r,reverse=False):
    if reverse:
        r = tuple(str(-D(r[i])) for i in (0,2,1)) + r[3:]
    return tuple(map(relation,p[:3],r[:3])) + (D(p[3])==D(r[3]),D(p[4])==D(r[4]))


def partitions(deaths=273, readmissions=865, unions=(516,584), sizes=(819,919)):
    """Yield all aggregate tables in death-only, readmission-only, both, neither order."""
    if len(unions)!=2 or len(sizes)!=2 or any(u<0 or u>n for u,n in zip(unions,sizes)):
        raise ValueError("invalid arms")
    both = deaths+readmissions-sum(unions)
    totals = deaths-both,readmissions-both,both
    if min(totals)<0:
        raise ValueError("impossible margins")
    for death_only, overlap in product(range(totals[0]+1),range(both+1)):
        first = death_only,unions[0]-death_only-overlap,overlap
        if 0 <= first[1] <= totals[1]:
            yield (first+(sizes[0]-unions[0],),
                   tuple(a-b for a,b in zip(totals,first))+(sizes[1]-unions[1],))


def mortality_gap(rows):
    a,b = rows
    return Fraction(a[0]+a[2],sum(a))-Fraction(b[0]+b[2],sum(b))


if __name__ == "__main__":
    if len(sys.argv)>1:
        print("registry checked",check_record(json.loads(Path(sys.argv[1]).read_text())))
    for key,p in PAPER.items():
        print(key,*(reconcile(p,REGISTRY[key],rev) for rev in (False,True)))
    gaps = [mortality_gap(x) for x in partitions()]
    print(len(gaps),len(set(gaps)),min(gaps),max(gaps))
