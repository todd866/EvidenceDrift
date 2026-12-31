"""Read Table 3 from the February 2023 working paper. No individual records."""
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
import re,subprocess,sys

if sha256(Path(sys.argv[1]).read_bytes()).hexdigest()!="1bfbb31fd260ad7d1fcd5a33fa42db7d045b82623920c0df5afe1ad134eec510":
    raise ValueError("Check PDF version")
text=subprocess.check_output(["pdftotext","-layout",sys.argv[1],"-"]).decode()
tab=text.split("Table 3: Treatment effects, well-being outcomes",1)[1].split("Notes:",1)[0]
labels=["Psychological well-being index","GHQ-12","Perceived Stress Scale (Cohen)",
        "Happiness (WVS)","Life satisfaction (WVS)","WHODAS disability assessment"]
gaps=[]
for label,sign in zip(labels,[1,-1,-1,1,1,-1]):
    line=tab.split(label,1)[1].split("(1.00)",1)[0].replace("−","-")
    base,c,t,b,ct,cb,tb,interaction=map(D,re.findall(r"-?\d+\.\d\d",line))
    n,=re.findall(r"\b53\d\d\b",line)
    delta=sign*(b-c)
    gaps.append(delta)
    print(label,n,"oriented cash, therapy, both",sign*c,sign*t,sign*b,
          "add therapy",delta,"p",cb,"interaction",sign*(b-c-t),"p",interaction)
assert gaps[1:5]==list(map(D,["-.10",".07","-.06",".17"]))
for weights in [(5,2,2,1),(1,2,2,5),(1,1,1,1)]:
    print(weights,sum(w*x for w,x in zip(weights,gaps[1:5]))/sum(weights))
