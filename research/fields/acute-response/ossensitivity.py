"""Read the cached aggregate ClinicalTrials.gov pages from osprecision.py and sponsor metadata."""
from collections import Counter
from decimal import Decimal as D
import json
from pathlib import Path
import re
import sys

import osprecision as osr
from math import log


def eligible(folder):
    import io
    from contextlib import redirect_stdout
    with redirect_stdout(io.StringIO()):
        return {(r[0], r[1], r[2]) for r in osr.audit(folder)}


def halfwidth(s):
    return D("0.5").scaleb(D(s).as_tuple().exponent)


def fails(triple, floor):
    (l, h, u) = map(D, triple)
    a, b, c = (max(floor, halfwidth(s)) for s in triple)
    return (h-b)**2 > (l+a)*(u+c) or (h+b)**2 < max(0,l-a)*max(0,u-c)


def analyze(folder, meta):
    assert json.loads((folder/"version.json").read_text()) == json.loads((meta/"version.json").read_text())
    sponsors = {}
    for file in sorted(meta.glob("page*.json")):
        for item in json.loads(file.read_text())["studies"]:
            p = item["protocolSection"]
            n = p["identificationModule"]["nctId"]
            assert n not in sponsors
            sponsors[n] = p["sponsorCollaboratorsModule"]["leadSponsor"]["name"]
    keys = eligible(folder)
    seen = set()
    rows = []
    for n, measures in osr.studies(folder):
        seen.add(n)
        for i,m in enumerate(measures,1):
            for j,a in enumerate(m.get("analyses",[]),1):
                if (n,i,j) not in keys:
                    continue
                triple = tuple(a[k] for k in ("ciLowerLimit","paramValue","ciUpperLimit"))
                assert all(re.fullmatch(r"\d*\.?\d+", x) and D(x)>halfwidth(x) for x in triple)
                rows.append((n,i,j,sponsors[n],triple))
    assert seen == set(sponsors) and len(rows) == len(keys)
    for label, subset in [("all", rows), ("AZ", [r for r in rows if r[3]=="AstraZeneca"]),
                           ("other", [r for r in rows if r[3]!="AstraZeneca"])]:
        print(label, len(subset),len({r[0] for r in subset}))
        for floor in map(D, ["0", "0.005", "0.05"]):
            flagged = [r for r in subset if fails(r[4],floor)]
            print(floor,len(flagged),len({r[0] for r in flagged}))
        print("precision",Counter(all(halfwidth(x)<D("0.005") for x in r[4]) for r in subset))
    for l,u,pl,pu in [(.7,1.05,.78,1.05),(.87,1.60,.87,1.51),(.86,1.02,.86,1.20)]:
        print("registry/paper weight", (log(pu/pl)/log(u/l))**2)
    for r in rows:
        if fails(r[4],D(0)):
            print(*r[:3],*r[4],fails(r[4], D("0.005")),fails(r[4],D("0.05")))


if __name__=="__main__":
    folder, meta = map(Path,sys.argv[1:3])
    if "--fetch" in sys.argv:
        osr.fetch(folder)
        osr.QUERY.update(fields="NCTId,LeadSponsor,BriefTitle",pageSize=500)
        osr.fetch(meta)
    analyze(folder,meta)
