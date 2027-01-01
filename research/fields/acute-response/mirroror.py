"""Reciprocal binary outcomes from seven Cochrane reviews. Optional local XML directory."""
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from hashlib import sha256
from itertools import combinations
from collections import Counter
import sys
import re

sources = {
    "mirtazapine": ("4158430","9d00291b931bc27dbc422f88daf3ec52bb729c5706a28eea50f38cf79ac3c4b7"),
    "sertraline": ("4163971","9b23b2564c54f197dcc63fd09b545aede2c54b81f73b9d0c7ceaea7b6cbdbaa2"),
    "escitalopram": ("4164382","80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e"),
    "milnacipran": ("4164845","6b41ef49284db157360233044432f73282f3f5d091c555551854684330dadc11"),
    "duloxetine": ("4169791","45d4b3581d0969d504fe501ee5f08660f6a85543dbe23be7f16ffdefc4c39c33"),
    "fluvoxamine": ("4171125","55e9257f20d9a6ad73716c85c5203212ec3d94e770b6162bab5f0ccbcd487d2a"),
    "citalopram": ("4204633","01d9df60b0150d3909ae7621a1a56ae6636de7b8726972d9753a30809cc3b061"),
}
labels = ["response","remission","all","inefficacy","adverse"]
# Comparison number, or (comparison, subgroup prefix) for drug-class tables.
mapping = {
    "sertraline": [1,4,10,11,12], "escitalopram":[1,4,7,8,9],
    "duloxetine":[1,3,8,9,10], "citalopram":[1,5,10,12,11],
    "milnacipran":[1,4,9,10,11],
    "mirtazapine": [(2,[2,5,7,None,8])],
    "fluvoxamine": [(3,[1,4,12,13,14]),(4,[1,4,10,11,12]),(5,[1,4,10,11,12])]
}
def flat(t):
    return " ".join("".join(t.itertext()).split())

data = {}
for drug,(pmc,digest) in sources.items():
    name = f"PMC{pmc}.1"
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml"
    raw = (Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(raw).hexdigest()==digest
    root = ET.fromstring(raw)
    assert flat(root.find(".//article-title")).lower().startswith(drug)
    for table in root.iter("table-wrap"):
        match = re.match(r"Comparison (\d+)",flat(table))
        if not match:
            continue
        number = int(match[1])
        for row in table.iter("tr"):
            cells = [flat(c) for c in row]
            if len(cells)!=5 or not cells[2].isdigit():
                continue
            other = cells[0].lower().split()[-1]
            if other not in sources or other==drug:
                continue
            keys = mapping[drug]
            if isinstance(keys[0],tuple):
                keys = dict(keys).get(number,[])
                index = int(cells[0].split('.')[0])
            else:
                index = number
            if index not in keys:
                continue
            outcome = labels[keys.index(index)]
            assert "Odds Ratio" in cells[3], cells
            values = tuple(map(float,re.findall(r"\d+\.\d+",cells[4])))
            if len(values)!=3 or min(values)==0:
                print("unusable",drug,cells,file=sys.stderr)
                continue
            key = drug,other,outcome
            assert key not in data
            data[key] = (int(cells[1]),int(cells[2]),values,number,cells[0])

positive = {"mirtazapine","milnacipran","fluvoxamine"}

def compatible(left,right,reverse):
    # Can the printed estimates and both limits describe one underlying interval?
    if not reverse:
        return left == right
    for x,y in zip(left,(right[0],right[2],right[1])):
        u,v = round(200*x),round(200*y)
        if not (u-1)*(v-1) <= 40000 <= (u+1)*(v+1):
            return False
    return True

def direction(triple,invert):
    _,lo,hi = triple
    return ((lo>1)-(hi<1)) * (-1 if invert else 1)

counts = Counter()
pairs = set()
for a,b in combinations(sorted(sources),2):
    for outcome in labels:
        x,y = data.get((a,b,outcome)),data.get((b,a,outcome))
        if not (x and y):
            counts["single" if x or y else "absent"] += 1
            continue
        pairs.add((a,b))
        flip_x = a in positive and outcome in labels[:2]
        flip_y = not (b in positive and outcome in labels[:2])
        same = x[:2]==y[:2]
        match = compatible(x[2],y[2],flip_x!=flip_y)
        dx,dy = direction(x[2],flip_x),direction(y[2],flip_y)
        counts["paired"] += 1
        counts["same totals" if same else "different totals"] += 1
        counts["compatible"] += match
        counts["same totals incompatible"] += same and not match
        counts["opposite"] += dx*dy<0
        counts["both include"] += dx==dy==0
        counts["both exclude same way"] += dx==dy!=0
        counts["one excludes"] += (dx==0)!=(dy==0)
        print(a,b,outcome,x,y,"same totals" if same else "different totals",
              "compatible" if match else "different",dx,dy,sep="\t")
print(len(pairs),dict(counts))
assert len(pairs)==9 and counts["paired"]==41 and counts["single"]==8
assert counts["same totals"]==22 and counts["same totals incompatible"]==5
assert (counts["both include"],counts["both exclude same way"],
        counts["one excludes"],counts["opposite"])==(35,5,1,0)
assert compatible((1.47,1.01,2.13),(.68,.47,.99),True)
assert not compatible((2.88,1.43,5.77),(.35,.17,.74),True)
