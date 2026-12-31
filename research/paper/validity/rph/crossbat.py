"""Reproduce Tian et al. Figs 5–7. Raw arm order throughout is surgery, non-surgery."""
from dataclasses import dataclass, replace
from itertools import product
from math import sqrt
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


@dataclass(frozen=True)
class Row:
    cohort: str
    month: int  # 60 denotes minimum follow-up
    n: int
    m: int
    a: float
    s: float
    b: float
    t: float

    def effect(self):
        return self.a-self.b, 1/(self.s**2/self.n+self.t**2/self.m)


def pool(rows, replay=False):
    if not replay and len({x.cohort for x in rows}) != len(rows):
        raise ValueError("Repeated cohort requires explicit covariance or separate horizons")
    dw = [x.effect() for x in rows]
    w = sum(v for _,v in dw)
    d = sum(x*v for x,v in dw)/w
    return d, d-1.96/sqrt(w), d+1.96/sqrt(w)


def bounds(n, a, b):
    if not 0 <= min(a,b) <= max(a,b) <= n:
        raise ValueError("impossible follow-up")
    return max(0,a+b-n), min(a,b)


# Visual transcription of Springer PDF pp. 7–8. Columns FAOQ, PCS, MCS.
plots = [
    ("RCT",60,40,37,[(51.7,8,49.6,10),(51.5,8,49.1,10),(52,9,52.6,10)]),
    ("Sydney",24,8,38,[(43.2,11.3,50.3,6.3),(47.1,9.7,50.8,8),(48.1,9.7,54.2,9.4)]),
    ("RCT",3,72,69,[(43.8,12,44.7,12.2),(47.1,10.5,46.8,11.6),(55,10.3,56.4,7.4)]),
    ("choice",6,18,211,[(44.9,14.6,48.9,19.7),(49.1,10.2,51.3,8.1),(55.7,9.5,58.1,6.9)])]
scores = ("FAOQ","PCS","MCS")
expected = [(-.72,-3.24,1.80),(.01,-2.24,2.26),(-1.79,-3.84,.26)]


def rows(i):
    return [Row(*x,*values[i]) for *x,values in plots]


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def sources(folder):
    def table(pmc):
        tree = ET.parse(folder / f"PMC{pmc}.1.xml")
        return [[" ".join("".join(c.itertext()).split()) for c in r]
                for r in tree.findall(".//table-wrap")[1].findall(".//tr")]
    def parse(s):
        return tuple(map(float, re.fullmatch(r"(\d+(?:\.\d+)?) \((\d+(?:\.\d+)?)\)",s).groups()))
    data = {}
    for row in table(5372107):
        if row[0].endswith("months"):
            month = int(row[0].split()[0])
            n,m = [int(x[2:]) for x in row[1:3]]
        key = row[0].split(",")[0]
        if key in scores:
            data["RCT",month,key] = Row("RCT",month,n,m,*parse(row[1]),*parse(row[2]))
    for row in table(5534062):
        key = row[0].split(",")[0]
        if key in scores:
            data["Sydney",24,key] = Row("Sydney",24,8,38,*parse(row[2]),*parse(row[1]))
    f = folder / "bmjopen-2016-013298supp_appendix.pdf"
    check(hashlib.sha256(f.read_bytes()).hexdigest()=="74227166330c2519cdc01f78b2dc00cf42f570b07074465631020caf12984a22","appendix version")
    text = subprocess.check_output(["pdftotext","-layout",str(f),"-"]).decode().replace("·",".")
    obs = text.split("Table S2.1:")[1].split("S3:")[0]
    for line in obs.splitlines():
        if match := re.match(r"(\d+) months\s+n=(\d+)\s+n=(\d+)",line):
            month,m,n = map(int,match.groups())
        if match := re.match(r"(FAOQ|PCS|MCS)a\s+([\d.]+) \(([\d.]+)\)\s+([\d.]+) \(([\d.]+)\)",line):
            key,b,t,a,s = match.groups()
            data["choice",month,key] = Row("choice",month,n,m,*map(float,(a,s,b,t)))
    check(len(data)==21,"missing arm summaries")
    return data


def summary(triple):
    return tuple(round(x,2) for x in triple)


def audit(folder):
    data = sources(folder)
    for i,key in enumerate(scores):
        late,old,early,obs = rows(i)
        check(old == data["Sydney",24,key] and early == data["RCT",3,key],"unmatched study")
        checked = data["choice",6,key]
        check(checked == (replace(obs,t=10.7) if i==0 else obs),"unexpected discrepancy")
        replay = summary(pool(rows(i),replay=True))
        check(replay==expected[i],"plot not reproduced")
        print(key,"review",replay,"drop late only",summary(pool([old,early,obs])))
        for month in (3,6,12):
            pair = [data[c,month,key] for c in ("RCT","choice")]
            print(key,month,"RCT, choice, mixed",*[summary(pool(x)) for x in ([pair[0]],[pair[1]],pair)])
        # Stress test only. These are different questions, not equiprobable analyses.
        for a,b in product((3,6,12),(3,6,12)):
            print("grid",key,a,b,*summary(pool([old,data["RCT",a,key],data["choice",b,key]])))


if __name__=="__main__":
    audit(Path(sys.argv[1]))
