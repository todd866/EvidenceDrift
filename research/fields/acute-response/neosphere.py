"""Python >=3.11, Poppler. Supply local copies in order.
https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf
https://clinicaltrials.gov/api/v2/studies/NCT00545688?fields=NCTId,BriefTitle,OutcomeMeasuresModule
"""
import hashlib
import json
from math import exp, log
from pathlib import Path
import re
import subprocess
import sys

pdf, source = map(Path,sys.argv[1:])
assert __debug__ and hashlib.sha256(pdf.read_bytes()).hexdigest() == "1322036f31a18f10c3169fc30034c7dc4190ac9022187cb693eeba22d9c988fc"
text = subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode()
rows = {}
for line in text.split("The reference for each trial")[0].splitlines():
    m = re.search(r"(\d+)\s+(?:Breast only|Breast and lymph nodes|NA)\s+[\d.-]+\s+([\d.]+)\s+([\d.]+)\s+([\d.-]+)\s*$", line)
    if m:
        rows[len(rows)+1] = (int(m[1]), float(m[2]), float(m[3]), None if m[4]=="-" else float(m[4]))
        if "NEOSPHERE" in line:
            print(" ".join(line.split()))
assert len(rows)==67 and [rows[i] for i in (31,32,33)] == [
    (214,1.83,.69,None),(214,.52,1.25,None),(203,.82,2.05,None)]
data = json.loads(source.read_text())
assert data["protocolSection"]["identificationModule"]["nctId"] == "NCT00545688"
m = data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
response, survival = m[4],m[15]
arms = ["Trastuzumab+Docetaxel","Trastuzumab+Pertuzumab+Docetaxel",
        "Trastuzumab+Pertuzumab","Pertuzumab+Docetaxel"]
ids = [f"OG00{i}" for i in range(4)]
for endpoint in (response,survival):
    assert [(g["id"],g["title"]) for g in endpoint["groups"]] == list(zip(ids,arms))
assert "Negative Lymph Nodes" in response["classes"][0]["title"]
size = {c["groupId"]:int(c["value"]) for c in response["denoms"][0]["counts"]}
pct = {c["groupId"]:float(c["value"]) for c in response["classes"][0]["categories"][0]["measurements"]}
counts = [[x for x in range(size[g]+1) if abs(100*x/size[g]-pct[g]) < .05] for g in ids]
assert counts == [[23],[42],[12],[17]]
a,b,c,d = [x[0]/size[g] for x,g in zip(counts,ids)]
assert [round(r,2) for r in (b/a,c/a,d/a,d/b)] == [1.83,.52,.82,.45]
for i,ctrl,test in [(31,0,1),(32,0,2),(33,1,3)]:
    s = survival["analyses"][i-31]
    assert s["groupDescription"]=="PFS" and float(s["paramValue"])==rows[i][2]
    assert set(s["groupIds"])=={ids[ctrl],ids[test]}
print("D/A, D/B",d/a,d/b)

blocks = [(29,30),(31,32,33),(36,37),(40,41),(26,45,61),(25,60),(23,51),
          (43,46,63),(48,53),(66,67)]
block = {i:g[0] for g in blocks for i in g}


def fit(points):
    total = sum(w for _,w,x,y in points)
    u = sum(w*x for _,w,x,y in points)/total
    v = sum(w*y for _,w,x,y in points)/total
    slope = sum(w*(x-u)*(y-v) for _,w,x,y in points)/sum(w*(x-u)**2 for _,w,x,y in points)
    return v, lambda x: v+slope*(x-u)


for replacement in (.82,.45,d/b,None):
    pts = [(block.get(i,i),n,log(replacement if i==33 else x),log(y))
           for i,(n,x,y,_) in rows.items() if i!=33 or replacement is not None]
    err = base = 0
    for k in sorted({r[0] for r in pts}):
        mean, pred = fit([r for r in pts if r[0]!=k])
        for group,w,x,y in pts:
            if group==k:
                err += w*(y-pred(x))**2
                base += w*(y-mean)**2
    print("response RR, held-out improvement",replacement,1-err/base)

missing = [i for i,r in rows.items() if r[-1] is None]
assert missing == [10,31,32,33,38,56,62,65]
for equal in (False,True):
    pts = [(i,1 if equal else n,log(x),log(os)) for i,(n,x,_,os) in rows.items() if os]
    assert len(pts)==59
    mean,pred = fit(pts)
    print("equal weights",equal,"baseline",exp(mean))
    for i in (10,38,56):
        print(i, exp(pred(log(rows[i][1]))))
    print("KEYNOTE full-cohort RR sensitivity",exp(pred(log(63/55.6))))
