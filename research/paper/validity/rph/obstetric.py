"""Reconcile CFAS supplementary figure 7 against COMPETE Table 4 and workbook."""
from collections import Counter
from contextlib import closing
from io import BytesIO
from xml.etree import ElementTree as ET
from statistics import mean
import openpyxl
from members import download
from fertility import fetch
from cfas import pool

# Liu last in every panel. Ho, Huang and Bellver where applicable.
FOREST = {
    "GDM": ((81,952,32,476),(27,448,33,454)),
    "HDP": ((18,952,12,476),(23,448,16,454)),
    "PE": ((7,306,4,285),(8,448,4,454)),
    "PTB": ((38,952,10,476),(12,186,9,219),(22,448,25,454)),
    "LGA": ((10,952,4,476),(19,448,13,454)),
    "SGA": ((14,952,5,476),(11,186,10,219),(14,448,13,454)),
}

NAMES = {"GDM":"Gestational diabetes mellitus", "HDP":"Hypertensive disorders of pregnancy",
         "PE":"Pre-eclampsia", "PTB":"Preterm birth", "SGA":"Small for gestational age",
         "LGA":"Large for gestational age", "low":"Low birth weight (<2500g)",
         "high":"High birth weight (>4000g)"}


def source_table():
    table, = ET.fromstring(fetch("PMC12193059","xml")).findall(
        ".//table-wrap[@id='pmed.1004630.t004']")
    out = {}
    for row in table.findall(".//tr"):
        a = [" ".join("".join(c.itertext()).split()) for c in row]
        if a[0] in NAMES.values():
            name = next(k for k,v in NAMES.items() if v==a[0])
            counts = tuple(int(a[j].split()[0]) for j in (2,1,4,3))
            # Singleton section precedes twins. Guard the denominators below.
            out.setdefault(name,counts)
    return out


def tabulate(rows):
    groups = [[],[]]
    for r in rows:
        if r[1] not in (0,1) or r[34] not in (0,1):
            raise ValueError("unknown assignment or birth")
        groups[r[1]].append(r)
    tallies, pairs = {}, {}
    for g,arm in enumerate(groups):
        single = [r for r in arm if r[49]==0]
        if any((r[49] in (0,1)) != bool(r[34]) for r in arm):
            raise ValueError("birth flag mismatch")
        # Workbook says grams but values are kg. Verify scale against Table 4.
        kg = [float(r[50]) for r in single]
        if round(mean(kg)*1000,1)!=(3354.7,3344.7)[g]:
            raise ValueError("weight unit changed")
        for label,col in [("GDM",42),("HDP",43),("PE",44),("PTB",47)]:
            if any(r[col] not in (0,1,None) for r in arm):
                raise ValueError("unknown outcome")
            tallies.setdefault(label,[]).append(sum(r[col]==1 for r in arm))
        for label,col,proxy,pred in [("SGA",68,"low",lambda x:x<2.5),
                                      ("LGA",69,"high",lambda x:x>4)]:
            if any(r[col] not in (0,1) for r in arm if r[34]) or any(
                    r[col+2] not in (0,1) for r in arm if r[49]==1):
                raise ValueError("missing size classification")
            cells = Counter((r[col],int(pred(x))) for r,x in zip(single,kg,strict=True))
            pairs[label,g] = tuple(cells[p] for p in [(1,1),(1,0),(0,1),(0,0)])
            tallies.setdefault(label,[]).append(sum(r[col] for r in single))
            tallies.setdefault(proxy,[]).append(sum(pred(x) for x in kg))
            tallies.setdefault(label+"_any",[]).append(
                sum(r[col]==1 or r[col+2]==1 for r in arm if r[34]))
    return tallies,pairs


def reconcile(tallies,table):
    result = {}
    for k in NAMES:
        if tuple(tallies[k])!=table[k][::2] or table[k][1::2]!=(
                (248,201) if k in ("GDM","HDP","PE","PTB") else (232,180)):
            raise ValueError("trial table mismatch "+k)
    for name,rows in FOREST.items():
        counts = rows[-1][::2]
        result[name] = [k for k in NAMES if table[k][::2]==counts]
    return result


def substitute(name,counts):
    rows = FOREST[name]
    _,n,_,m = rows[-1]
    return rows[:-1]+((counts[0],n,counts[1],m),)


if __name__=="__main__":
    with closing(openpyxl.load_workbook(BytesIO(download("s010.xlsx")),read_only=True)) as book:
        stream = book["data"].values
        next(stream)
        tallies,pairs = tabulate(stream)
    table = source_table()
    print("matches",reconcile(tallies,table),"paired",pairs)
    for name,rows in FOREST.items():
        print(name,pool(rows)[:3])
        if name in ("SGA","LGA"):
            for key in (name,name+"_any"):
                alt = substitute(name,tallies[key])
                print(key,alt[-1],pool(alt)[:3])
    expected = {k:[{"SGA":"low","LGA":"high"}.get(k,k)] for k in FOREST}
    if reconcile(tallies,table)!=expected or pairs!={
            ("SGA",0):(5,5,9,213),("SGA",1):(4,2,9,165),
            ("LGA",0):(19,19,0,194),("LGA",1):(13,14,0,153)}:
        raise ValueError("recheck arm mapping and overlap")
