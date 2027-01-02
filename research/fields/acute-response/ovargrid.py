"""Screen all rows of Table 1. An incompatible grid is a prompt to check denominators."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from subprocess import check_output
import tempfile
from pathlib import Path
import xml.etree.ElementTree as ET

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC12781454.1/PMC12781454.1.xml"
xml = urlopen(url, timeout=30).read()
assert sha256(xml).hexdigest()=="e9aad441325212565257bde9cfd7657482e0f25f706d8e28741678b07a99c202"
table = ET.fromstring(xml).find(".//table")
counts = Counter()
seen, flagged = set(),set()
for tr in table.iter("tr"):
    cells = ["".join(c.itertext()).strip() for c in tr]
    if len(cells)==1:
        group = cells[0]
        continue
    if not cells[0].isdigit():
        continue
    assert len(cells)==12
    counts[group,"total"] += 1
    if cells[9:11] == ["NA","NA"]:
        continue
    p,n = map(int,cells[3:5])
    ref = cells[1].strip()
    seen.add((group,ref))
    se,sp = map(F,cells[9:11])
    auc = F(cells[7])
    half = F(1,200)
    def gap(rate,size):
        return abs(rate-F(round(rate*size),size))
    errors = gap(se,p),gap(sp,n)
    counts[group,"assessed"] += 1
    if max(errors)>half:
        flagged.add((group,ref))
        counts[group,"off"] += 1
        print(group,cells[0],ref,cells[5],*(round(float(x),5) for x in errors))
    counts[group,"both"] += min(errors)>half
    counts[group,"wide"] += max(errors)>2*half
    margin = F(1,2*10**len(cells[7].partition(".")[2]))
    if auc+margin < (se-half)*(sp-half) or auc-margin > 1-max(0,1-se-half)*max(0,1-sp-half):
        print("Check ROC geometry",group,cells[0],se,sp,auc)
for g in sorted({k[0] for k in counts}):
    print(g,{k:v for (s,k),v in counts.items() if g==s},
          "references",sum(s==g for s,_ in seen),"flagged",sum(s==g for s,_ in flagged))

# Cross-check ovarian row 32 against the source, including all four Table 1 markers.
pdf = urlopen("https://por.hu/2018/24/4/0739/0739a.pdf",timeout=30).read()
assert sha256(pdf).hexdigest()=="41f6d4fd3ceb4f6c9124783f0008b6c7d0973d6314729d8b6ad8ef28480e64de"
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"source.pdf"
    path.write_bytes(pdf)
    text = check_output(["pdftotext","-layout",str(path),"-"],encoding="utf8")
assert "cutoff value of 0.979 for miR-193a-5p" in text
for name,auc,tp,tn in [("miR-193a-5p","0.708",30,29),("HE4","0.877",7,29),
                        ("CA125","0.900",23,27),("model","0.996",42,39)]:
    assert any(line.split()[:2]==[name,auc] and f"({tp}/45)" in line and
               f"({tn}/40)" in line for line in text.splitlines())
    upper = 1-F((45-tp)*(40-tn),1800)
    print(name,auc,float(upper),F(auc)-F(1,2000)>upper)
for a in (.979,.708):
    variance = (a*(1-a)+44*(a/(2-a)-a*a)+39*(2*a*a/(1+a)-a*a))/1800
    halfwidth = 1.96*variance**.5
    print("Hanley and McNeil",a,round(a-halfwidth,3),min(1,round(a+halfwidth,3)))
