"""Annual NHS archive, national transitions and within-board feasibility."""
from zipfile import ZipFile
from pathlib import Path
import csv, hashlib, io, sys

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "f485f64d099dac748f0e775a6c0795afa5b9c26f75e679bda685e4611d6911cc":
    raise ValueError("Check release and metadata")
z = ZipFile(io.BytesIO(raw))
def extract(suffix, variable, categories):
    source, = [name for name in z.namelist() if name.endswith(suffix)]
    out = {}
    with io.TextIOWrapper(z.open(source), encoding="cp1252") as f:
        for row in csv.DictReader(f):
            if row["OrgType"] not in ("England", "ICB") or row["VariableType"] != variable:
                continue
            if categories and row["VariableA"] not in categories:
                continue
            key = row["OrgCode"], row["VariableA"] if categories else "Total"
            assert key not in out
            out[key] = row
    return out

E, U = "Employed", "Unemployed and actively seeking work"
main = extract("main2.csv", "Total", [])
emp = extract("employment-status-2.csv", "Employment status at start of treatment", [E,U,"Total"])
assert len(main) == 44 and len(emp) == 132
F = "Count_FinishedCourseTreatment"
for code, _ in sorted(main):
    m = main[code, "Total"]
    assert m[F] == emp[code, "Total"][F]
    n, r = int(m[F]), int(m["Count_ReliableRecovery"])
    down = int(emp[code,E]["CountEmploymentStatusEndTreatment_UnemployedAndSeekingWork"])
    up = int(emp[code,U]["Count_EmploymentStatusEndTreatment_Employed"])
    if code == "All":
        print("n reliable E U E-to-U U-to-E", n,r,emp[code,E][F],emp[code,U][F],down,up)
        print("gross, net, extremes for balance in reliable group", down+up,up-down,-down,up)
        base, contact = (int(m["Count_FinishedTreatmentFirst6Months"+k]) for k in ("","FollowUp"))
        print("follow field",contact,base,100*contact/base)
    else:
        # Both flows fit even in the smaller group under nearest-five rounding.
        assert down+up+4 <= min(r-2,n-r-4)
top = sorted(((int(m["Count_FinishedTreatmentFirst6MonthsFollowUp"]),
               int(m["Count_FinishedTreatmentFirst6Months"]),code)
              for (code,_),m in main.items() if code not in ("All","UNKNOWN")
              and m["Count_FinishedTreatmentFirst6MonthsFollowUp"] != "*"), reverse=True)[:2]
print(top, "minimum contact share, maximum base share",
      sum(k-2 for k,_,_ in top)/contact, sum(k+2 for _,k,_ in top)/base)
