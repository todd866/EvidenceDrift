"""Python 3.11+, Poppler pdftotext. Local Table S1 PDF and ClinicalTrials.gov JSON.
https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf
https://clinicaltrials.gov/api/v2/studies/NCT00553358?fields=NCTId,BriefTitle,OutcomeMeasuresModule
"""
from hashlib import sha256
import json
from math import log
from pathlib import Path
import re
import subprocess
import sys

pdf, registry = map(Path, sys.argv[1:3])
assert __debug__ and sha256(pdf.read_bytes()).hexdigest() == "1322036f31a18f10c3169fc30034c7dc4190ac9022187cb693eeba22d9c988fc"
text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"]).decode()
rows = {}
pattern = r"(\d+)\s+(Breast only|Breast and lymph nodes|NA)\s+([\d.-]+)\s+([\d.]+)\s+([\d.-]+)\s+([\d.-]+)\s*$"
for line in text.split("The reference for each trial")[0].splitlines():
    if m := re.search(pattern, line):
        rows[len(rows)+1] = (line.split()[0], int(m[1]), float(m[4]), float(m[5]),
                             None if m[6] == "-" else float(m[6]))
assert len(rows) == 67 and rows[52][0] == "GeparDUO"
assert rows[29][:3] == ("NEOALTO",303,0.84) and rows[30][:3] == ("NEOALTO",301,1.74)
# Group shared labels, including distinct strata or factorial comparisons within a trial.
blocks = [(29,30),(31,32,33),(36,37),(40,41),(26,45,61),(25,60),(23,51),
          (43,46,63),(48,53),(66,67)]
block = {i:g[0] for g in blocks for i in g}
for g in blocks:
    assert len({rows[i][0] for i in g}) == 1

data = json.loads(registry.read_text())
assert data["protocolSection"]["identificationModule"]["nctId"] == "NCT00553358"
ms = data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]


def values(m):
    return [int(t["value"]) for t in m["categories"][0]["measurements"]]


def counts(m):
    return [int(t["value"]) for t in m["denoms"][0]["counts"]]


assert values(ms[0]["classes"][0]) == [38,44,78] and counts(ms[0]) == [154,149,152]
assert counts(ms[10]) == [152,154,149] and values(ms[10]["classes"][0]) == [26,31,32]
for i in (10,13):
    a = ms[i]["analyses"][0]
    print(i+1, a["groupIds"], a["paramValue"], a["ciLowerLimit"], a["ciUpperLimit"])
for c in ms[14]["classes"]:
    print(c["title"], values(c), counts(c))
print("Breast only", (38/154)/(44/149), (78/152)/(44/149))
# All integer tables compatible with arm sizes, 15 exclusions, two rounded
# percentages and the absolute difference in the 2012 report (percentage points).
solutions = []
for a in range(139,155):
    for b in range(134,150):
        c = 440-a-b
        if 137 <= c <= 152:
            x,y = round(.2*a),round(.276*b)
            for z in range(c+1):
                if abs(x/a-.2)<.0005 and abs(y/b-.276)<.0005 and abs(z/c-y/b-.193)<.0005:
                    solutions.append((x,a,y,b,z,c))
assert solutions == [(30,150,40,145,68,145)]
node = {29:(30/150)/(40/145),30:(68/145)/(40/145)}
print("Node-inclusive",node)


def score(endpoint, equal=False, replace=False, flip="none", omit=None):
    points = []
    for i,(_,n,r,dfs,os) in rows.items():
        y = dfs if endpoint == "DFS" else os
        k = block.get(i,i)
        if not y or k == omit:
            continue
        x = node.get(i,r) if replace else r
        if i == 52 and flip != "none":
            x = 1/x
            if flip == "both":
                y = 1/y
        points.append((k,1 if equal else n,log(x),log(y)))
    groups = {p[0] for p in points}

    def errors(holdout):
        train = [p for p in points if p[0] != holdout]
        test = [p for p in points if p[0] == holdout] if holdout else train
        weight = sum(w for _,w,x,y in train)
        u = sum(w*x for _,w,x,y in train)/weight
        v = sum(w*y for _,w,x,y in train)/weight
        b = sum(w*(x-u)*(y-v) for _,w,x,y in train)/sum(w*(x-u)**2 for _,w,x,y in train)
        return (sum(w*(y-v-b*(x-u))**2 for _,w,x,y in test),
                sum(w*(y-v)**2 for _,w,x,y in test))

    full,null = errors(None)
    out,base = zip(*(errors(k) for k in sorted(groups)))
    return len(points),len(groups),1-full/null,1-sum(out)/sum(base)


for end in ("DFS","OS"):
    print(end, "comparisons, groups, in-sample R2, held-out relative error reduction")
    for options in ({},{"equal":True},{"replace":True},{"flip":"response"},{"flip":"both"},{"omit":52}):
        print(options, score(end, **options))
