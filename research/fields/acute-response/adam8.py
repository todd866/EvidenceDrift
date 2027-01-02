"""Audit the archived Zhang et al. PDF with Poppler and Python 3."""
from hashlib import sha256
from math import erfc, sqrt
from pathlib import Path
import re
from subprocess import check_output
import sys

pdf = Path(sys.argv[1]).resolve()
assert sha256(pdf.read_bytes()).hexdigest() == "6d331fef6d76f19090baa9e6cfb8660b794a95e7be5cceea751ef9939273e711"
def page(n):
    return check_output(["pdftotext", "-layout", "-f", str(n), "-l", str(n),
                         str(pdf), "-"], encoding="utf8")

s = page(5).split("Clinicopathological ")[-1]
rows = re.findall(r"^ *[^()\n]+\((\d+)\) +(\d+) +(\d+) *(0\.\d+)?", s, re.M)
assert len(rows) == 20, rows
bad = 0
for i, name in enumerate("age sex size grade cirrhosis recurrence metastasis HBsAg AFP stage".split()):
    (n,a,b,p), (m,c,d,_) = rows[2*i:2*i+2]
    n,a,b,m,c,d = map(int, (n,a,b,m,c,d))
    assert (a+c,b+d,n+m) == (45,60,105)
    bad += int(a+b != n)
    chi2 = 105*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
    print(name, (n,m), (a+b,c+d), p, round(erfc(sqrt(chi2/2)),5))
    if name == "AFP":
        assert (a,b,c,d) == (3,14,42,46)
        print("high ADAM8 shares by increasing AFP stratum", b/(a+b), d/(c+d))
assert bad == 8
pairs = re.findall(r"(\d+\.\d+)–(\d+\.\d+)\s+(0\.\d+)",page(6))
flags = [(l,h,p) for l,h,p in pairs if (float(l)<=1<=float(h)) == (float(p)<.05)]
print(len(pairs),len(flags),flags)
assert (len(pairs),len(flags)) == (18,9)
