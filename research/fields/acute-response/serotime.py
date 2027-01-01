"""Check PMC13319255 v1 aggregate tables and Results. Python standard library."""
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13319255.1/PMC13319255.1.xml"
with urlopen(url, timeout=30) as response:
    data = response.read()
assert sha256(data).hexdigest() == "eda8f59663aa309e003f0a9b75564af3439af6a061941fd5621229b053f47483"
root = ET.fromstring(data)


def clean(node):
    return "".join("".join(node.itertext()).split()).translate(
        str.maketrans("−–—", "---"))


def rows(number):
    return [[clean(cell) for cell in row]
            for row in root.findall(f".//table-wrap[@id='Tab{number}']//tr")]


bands = ["2004-2006", "2007-2009", "2010-2012", "2013-2016"]
counts = {r[0]: tuple(int(c.split("(")[0]) for c in r[-2:])
          for r in rows(1) if r[0] in bands}
pairs = [counts[b] for b in bands]
assert pairs == [(40, 1), (52, 4), (27, 16), (34, 25)]
total, observed = map(sum, zip(*pairs))
assert (total, observed) == (153, 46)
for band, (n, m) in counts.items():
    print(band, m, n, round(m/n, 4))
print("later/earlier coverage", (41/61)/(5/92))
print("Kish effective n for calendar weights", total**2/sum(n*n/m for n,m in pairs))
print("largest single weight share", max(n/m for n,m in pairs)/total)
cell = next(r[-1] for r in rows(2) if r[0] == "Serotonin")
assert cell == "-1.62(-2.88,-0.36)", cell
assert "-1.62,95%CI=-2.28--0.36" in clean(root.find("body"))
for lo in (-2.88, -2.28):
    print("lower limit, midpoint, implied ratio limits", lo, (lo-.36)/2, 2**lo, 2**-.36)
