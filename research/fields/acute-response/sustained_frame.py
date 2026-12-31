"""Audit OSF gtezd, Supplement D and J.1. Pass the original PDF as argv[1]."""
import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

pdf = Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == "42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba"
text = subprocess.check_output(["pdftotext","-layout",str(pdf),"-"],text=True)
section = text.split("D. Characteristics of included studies")[-1].split("E. Classification of interventions")[0]
arms, sizes, studies = Counter(), Counter(), {}
for line in section.splitlines():
    match = re.search(r"Response imputed|Response at 1-year|author(?:s'|'s) definition",line)
    if not match:
        continue
    name, design, rest = re.split(r"\s+([BC])\s+",line,maxsplit=1)
    name = name.strip()
    kind = "author" if match[0].startswith("author") else match[0]
    size = re.search(r"\s(?:DSM\S*|ICD\S*|RDC|Feighn)\s+(\d+(?:\.\d+)?)\s",rest)
    n = float(size[1])  # split allocations can be fractional
    assert studies.setdefault(name,(design,kind)) == (design,kind)
    arms[kind] += 1
    sizes[kind] += n

assert (len(studies),sum(arms.values()),sum(sizes.values())) == (81,211,13722)
assert Counter(d for d,k in studies.values()) == {"B":64,"C":17}
print(Counter(k for d,k in studies.values()),arms,sizes)
print(Counter(studies.values()))
j = text.split("J.1")[-1].split("J.2")[0]
assert "19 studies were included" in j
# Article Table 2 vs standard care, each OR and printed 95% limits
main = {"COM->COM":(2.90,1.68,5.01),"COM->nat":(1.97,1.51,2.58),
        "PSY->PSY":(1.76,.97,3.21),"PSY->nat":(1.83,1.20,2.78),
        "PHA->PHA":(1.15,.69,1.92),"PHA->nat":(1.10,.70,1.73)}
narrow = {k:tuple(map(float,(o,l,h))) for k,o,l,h in re.findall(
    r"(\w+->\w+)\s+([\d.]+)\s+\[([\d.]+);\s+([\d.]+)\]",j.split("Sustained response")[0]) if k in main}
assert narrow.keys() == main.keys()
for k in main:
    print(k,main[k],narrow[k])
for table in (main,narrow):
    print("above 1, lower limit above 1",sum(o>1 for o,l,h in table.values()),
          sum(l>1 for o,l,h in table.values()))
