"""Public trial Table 4. All bounds use integers in thousandths."""
from hashlib import sha256
from itertools import combinations
from urllib.request import urlopen
import re
from xml.etree import ElementTree

def source(pmc, digest):
    prefix = f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/"
    raw = urlopen(prefix + f"PMC{pmc}.1.xml", timeout=40).read()
    assert sha256(raw).hexdigest() == digest
    return ElementTree.fromstring(raw)

def text(node):
    return " ".join("".join(node.itertext()).split())

def cell(value):
    mean, sd = re.findall(r"\d+(?:\.\d+)?", value)
    def bounds(s):
        places = len(s.partition(".")[2])
        unit = 10**(3-places)
        mid = int(s.replace(".","")) * unit
        return mid-unit//2, mid+unit//2
    return bounds(mean), bounds(sd)

def gap(pair, cells, high):
    a,b = (cells[i][0] for i in pair)
    if high:
        return max(a[1]-b[0], b[1]-a[0])
    return max(0, a[0]-b[1], b[0]-a[1])

trial = source(8452833, "7e543f33abba17cba45b2815e1760fedf858870a33e62bbf6490df93e92cbe96")
guide = source(13613263, "4448a81726b28e8f4c5098d60aff057ed6fa0ad2d82b8477682debbfa867ff71")
assert "age 18 to 50 years" in text(trial)
assert "10.18502/ijps.v16i3.6252" in text(trial)
ref = list(guide.iter("ref"))[178]
assert "Fatigue in Cancer Patients" in text(ref)
section = next(a for a in guide.iter("sec") if a.findtext("label")=="3.1.11")
assert "179, 180, 181, 182, 183, 184, 185" in text(section)
print(text(next(a for a in section.iter("sec") if a.findtext("label")=="3.1.11.3")))
tables = list(trial.iter("table-wrap"))
print([text(row) for row in list(tables[2].iter("tr"))[-3:]])
rows = [[text(c) for c in row] for row in tables[3].iter("tr")]
n = [19,19,20]
assert [int(k) for k in re.findall(r"n=(\d+)", " ".join(rows[1]))] == n
pairs = list(combinations(range(3),2))
for a,b in zip(rows[2::2], rows[3::2]):
    x,y = list(map(cell,a[2:5])),list(map(cell,b[2:5]))
    A = sum((k-1)*r[1][0]**2 for k,r in zip(n,x))
    C = sum((k-1)*r[1][1]**2 for k,r in zip(n,y))
    total = 58*C + sum(n[i]*n[j]*gap((i,j),y,True)**2 for i,j in pairs)
    assert 4*total < 9*58*A
    gaps = [max(0,2*gap(p,y,False)-3*gap(p,x,True)) for p in pairs]
    numerator = 27*sum(n[i]*n[j]*g*g for (i,j),g in zip(pairs,gaps))
    denominator = 4*58*C
    print(a[0], "F",a[5],"lower bound",numerator/denominator,
          "A C total gaps",A,C,total,gaps)
    exceeds = numerator*1000 > (int(a[5].replace(".",""))*10+5)*denominator
    assert exceeds == (a[0] in ("Depression","Anxiety"))
