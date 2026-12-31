"""Read aggregate tables directly from the AER paper and appendix with pdftotext."""
import hashlib, subprocess, sys
from pathlib import Path
from decimal import Decimal as D

def paper(path, sha):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=sha:
        raise ValueError("Inspect changed PDF")
    text=subprocess.check_output(["pdftotext","-layout",path,"-"]).decode()
    return text.replace("−","-").replace("\u00ad","")

def row(block, label, n):
    for line in block.splitlines():
        if line.strip().startswith(label):
            nums=list(map(D,line.strip()[len(label):].split()))
            assert len(nums)==n
            return nums
    raise ValueError(label)

def gaps(text, anchor, n, qlabel, qn):
    block=text.split(anchor,1)[1]
    delta=[a-b for a,b in zip(row(block,"Work",n),row(block,"Cash",n))]
    q=row(block,qlabel,qn)
    print(anchor, "work minus cash", *delta, "q", *q)
    return delta,q

m=paper(sys.argv[1],"fc4a6b15b2bbc9f9d8de30ddcc4cb79e6fc720ee67a073ec23e02e44c71542fe")
a=paper(sys.argv[2],"97c4a7e6066fefed90e2c06517979d76c5d493fb347fc4572ea2107c612d0cb6")
gaps(m,"Table 2—Impacts on Psychosocial Wellbeing",8,"Shrp. q-val: work = cash",7)
gaps(m,"Table 6—Employment Impacts on Purposefulness",3,"Shrp. q-val: work = cash",3)
items,q=gaps(a,"Table A2: Treatment effects for sub-components",11,"Shrp. q-val Work=Cash",11)
assert all(v<=D("-.17") for v in items[:9])
print("symptom days, cash minus work",min(-v for v in items[:9]),max(-v for v in items[:9]),
      "q below .05",sum(v<D(".05") for v in q[:9]))
gaps(a,"Table A4: Persistence in psychosocial effects",8,"Shrp. q-val: Cash = Work",7)
