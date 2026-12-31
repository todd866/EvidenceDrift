"""Check Henderson et al., PMC6518383, Table S5.1. Pass local ZIP or fetch public copy."""
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from scipy.stats import t

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6518383.1/S0033291718001940sup001.zip"
data = Path(argv[1]).read_bytes() if len(argv)>1 else urlopen(url,timeout=30).read()
assert sha256(data).hexdigest()=="c9adfb7e8476b0226b41e3a277add8cb77b0a848d4b165d09e449e1b19247d11"
with ZipFile(BytesIO(data)) as z:
    with ZipFile(BytesIO(z.read("S0033291718001940sup001/Table_S5.1.docx"))) as doc:
        root=ET.fromstring(doc.read("word/document.xml"))
rows=[["".join(c.itertext()).strip() for c in r.findall("{*}tc")] for r in root.findall(".//{*}tr")]
def first(s):
    return F(s.split("(")[0].strip().rstrip("*"))
flags=[]
for label in ("threshold is lower","threshold is higher","Multiply imputed"):
    start=next(i for i,r in enumerate(rows) if label in r[0])
    for j,metric,scale in [(2,"QALY",1000),(3,"Costs",1)]:
        row=rows[start+j]
        assert row[0].startswith(metric)
        control,*values=[first(x)*scale for x in row[1:]]
        for k,arm in enumerate(["combined","CBA","PCA"]):
            implied,printed=values[k]-control,values[k+3]
            # Two rounded means and one rounded contrast. Inclusive ties.
            if 2*abs(implied-printed)>3:
                flags.append((label,metric,arm,implied,printed))
                print(label,metric,arm,implied,printed)
print("flagged / 18",len(flags))
for n in (22,489):
    for r in (.03,.035):
        print("Pearson",n,r,2*t.sf(r*((n-2)/(1-r*r))**.5,n-2))
print("visitor time saving", (172.7*77-116.8*79)/60)
print("paired EPDS to base model",411/767,1035/1474)
for saved,q in [(82,.002),(47,.003)]:
    print("net benefit GBP, minutes to offset saving", saved+20000*q,60*saved/79)
