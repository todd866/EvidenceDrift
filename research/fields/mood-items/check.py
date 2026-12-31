from decimal import Decimal
import hashlib, io, sys
from pathlib import Path
from urllib.request import urlopen
import openpyxl

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx"
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=30).read()
assert hashlib.sha256(raw).hexdigest()=="e75a8891d266ea671cba33b7029377c2927fb96db2c030600d6607c1e5d6e5b0"
book = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
rows = {}
for r in list(book["Figs 1 to 3"].values)[1:]:
    if r[0] not in ("Placebo","SSRI","Amitriptyline","Venlafaxine"): continue
    assert r[3]=="MRZ" and r[4]==r[6]
    group = rows.setdefault((r[0],r[4]),{})
    assert r[1] not in group
    group[r[1]]=r
def units(x):
    v=Decimal(str(x))*100000
    return round(v)
print("control day total mood five rest sum")
for (arm,day),g in sorted(rows.items()):
    if arm!="SSRI" and day!=42: continue
    items={i:units(g[f"HDRS-{i}"][7]) for i in range(1,18)}
    five=sum(items[i] for i in [4,5,6,12,16])
    rest=sum(items.values())-five
    total=units(g["HDRS-17-sum"][7])
    print(arm,day,total,items[1],five,rest,rest+five)
    if arm=="SSRI" and day==42:
        assert g["HDRS-17-sum"][14]<0<g["HDRS-1"][13]
        assert g["HDRS-6-sum"][13]<0<g["HDRS-6-sum"][14]
        print("items", list(items.values()))
        print("minimum omissions to reverse",next(i for i in range(18) if sum(sorted(items.values())[i:])>0))
        from itertools import combinations
        flips=[s for s in combinations(items,5) if sum(items.values())>sum(items[i] for i in s)]
        print("five-item reversals",flips)
        assert (five,rest,total,items[1])==(-73940,5177,-71180,12890)
