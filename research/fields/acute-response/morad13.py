"""NICE NG222. Optional local B1, B3, review B and B4 in that order."""
from hashlib import sha256
from io import BytesIO
from math import sqrt, log, exp, erfc
from pathlib import Path
from subprocess import check_output
from sys import argv
from openpyxl import load_workbook
import pymupdf

if not __debug__:
    raise RuntimeError("Verification needs assertions")
def source(i,slug,digest):
    url="https://www.nice.org.uk/guidance/ng222/evidence/"+slug
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(["curl","-fsSL",url])
    assert sha256(raw).hexdigest()==digest
    return raw

b1=source(1,"b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871",
          "906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892")
b3=source(2,"b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873",
          "002dda1bdf45ad41db7e44948cc39643b5ed1f8d8fb655965db3448781b326ac")
review=source(3,"b-treatment-of-a-new-episode-of-depression-pdf-11131004415",
              "fa6e79e6cd27d9f854745ff1f11d2bd23cde0919c1eea2b1ddfc239a30c469c3")
b4=source(4,"b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874",
          "e6db4f27dd5ebd54e5fa7339d517df31efae44f65266ce536d50391063c483c3")
def sheet(raw,name):
    return list(load_workbook(BytesIO(raw),read_only=True,data_only=True)[name].values)
rows=sheet(b1,"Primary endpoint outcomes")
r=rows[442]
assert r[0]=="Moradveisi 2013" and r[5]==2
def pair(i):
    return r[i],r[i+34]
assert pair(6)==("Behavioural activation (BA) individual","Sertraline")
assert [rows[3][i] for i in (9,12,16,38,39)]==["Disc Any reason","Number Rem","Number Resp","N_Rand","N_Compl"]
assert [pair(i) for i in (9,12,16,38,39)]==[(10,30),(41,24),(44,33),(50,50),(40,20)]
# Manual transcriptions: trial Results (doi:10.1192/bjp.bp.112.113696), B3 raster plots.
lost=(5,15)
complete=tuple(n-x for n,x in zip(pair(38),lost))
assert complete==(45,35) and pair(9)==tuple(100*x//50 for x in lost)
figures={19:(41,24),20:(44,33),21:(10,30)}
page=pymupdf.open(stream=b3,filetype="pdf")[27]
assert "Figure 21: Discontinuation (any)" in " ".join(page.get_text().split())
assert [figures[i] for i in (19,20,21)]==[pair(i) for i in (12,16,9)]
def rr(events,ns):
    a,b=events
    n,m=ns
    ratio=a*m/(b*n)
    se=sqrt(1/a-1/n+1/b-1/m)
    return tuple(round(x,4) for x in (a/n-b/m,ratio,ratio*exp(-1.96*se),
                 ratio*exp(1.96*se),erfc(abs(log(ratio)/se)/sqrt(2))))
for name,ev,ns in [("B3 dropouts",pair(9),pair(38)),("trial dropouts",lost,pair(38)),
                   ("B3 response",pair(16),pair(38)),("completer response",pair(16),complete),
                   ("B3 remission",pair(12),pair(38)),("completer remission",pair(12),complete)]:
    print(name,ev,ns,"RD RR low high p",rr(ev,ns))
assert all(x>n for x,n in zip(pair(16),pair(39)))
assert all(x<=n for x,n in zip(pair(16),complete))
text=" ".join(pymupdf.open(stream=review,filetype="pdf")[484].get_text().split())
assert "Moradveisi 2013" in text and "number of responders was equal to the number of completers" in text
# B4 class comparisons. Test numerical agreement only.
table=sheet(b4,"More severe")
for i,(a,b) in enumerate([pair(12),pair(16)],5):
    row=table[i-1]
    assert row[:2]==("Behavioural therapies individual","SSRI")
    odds=b*(50-a)/(a*(50-b))
    se=sqrt(1/a+1/b+1/(50-a)+1/(50-b))
    s=f"{odds:.2f} [{odds*exp(-1.96*se):.2f}, {odds*exp(1.96*se):.2f}]"
    print(i,s,row[3])
    assert s==row[3]
for i in (16,12):
    a,b=pair(i)
    print("missing outcome bounds in points",2*(a-b-lost[1]),2*(a+lost[0]-b))
