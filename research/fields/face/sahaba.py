"""Aggregate Jebel Sahaba checks. No inventory or images written."""
import hashlib
import re
import subprocess
import xml.etree.ElementTree as ET

import pymupdf

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC8159958.1/"
COLS = (293,324,354,387,423,461,496,534)


def fetch(name, digest):
    data = subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","90",BASE+name])
    assert hashlib.sha256(data).hexdigest() == digest
    return data


def inventory(page):
    # Compare text order including blank cells with horizontal position of every x.
    text = re.split(r"\nJS ",page.get_text())[1:]
    words = page.get_text("words")
    ys = sorted(b for a,b,_,_,s,*_ in words if a<50 and s=="JS")
    marks = [(round(a),b) for a,b,_,_,s,*_ in words if s=="x"]
    rows = []
    for line,y in zip(text,ys,strict=True):
        fields = [t.strip() for t in line.splitlines()]
        assert fields[2] in ("MA","IMM") and set(fields[5:13]) <= {"","x"}
        cells = tuple(t=="x" for t in fields[5:13])
        assert cells == tuple(any(a==x and abs(y-b)<3 for a,b in marks) for x in COLS)
        assert (not cells[3] or cells[2]) and (not cells[7] or cells[6])
        rows.append((fields[2],cells))
    assert sum(sum(c) for _,c in rows)==len(marks)
    return rows


def summary(data, cols):
    pairs = [(any(c[i] for i in cols),any(c[i+4] for i in cols)) for _,c in data]
    return (sum(h or u for h,u in pairs),sum(h for h,u in pairs),
            sum(u for h,u in pairs),sum(h and u for h,u in pairs))


def recover(n, percent):
    # Nonnegative, rounded to the nearest tenth, half up.
    p = int(percent.replace(".",""))
    assert re.fullmatch(r"\d+\.\d",percent)
    value, = [v for v in range(n+1) if (2*p-1)*n <= 2000*v < (2*p+1)*n]
    return value


def run():
    doc = ET.fromstring(fetch("PMC8159958.1.xml",
        "d932e8250e10ec751c13a4b1f3462fa34f3e9ba9d599a76a7e637fef26051a4d"))
    one,two = [[["".join(cell.itertext()).strip() for cell in row]
                for row in tab.findall(".//tr")] for tab in doc.findall(".//table-wrap")]
    with pymupdf.open(stream=fetch("41598_2021_89386_MOESM1_ESM.pdf",
            "740f4dacbe29d3fa368915cdbd92023261c2f8d2e3a7a9454854b1d36bf6f81b"),filetype="pdf") as pdf:
        rows = inventory(pdf[16])+inventory(pdf[17])
    groups = [rows]+[[r for r in rows if r[0]==age] for age in ("MA","IMM")]
    assert list(map(len,groups))==[61,43,18]
    print("category any healed unhealed both")
    for start,label,cols in [(4,"lesion",(0,1,2)),(8,"trauma",(1,2)),(13,"projectile",(2,)),(17,"embedded",(3,))]:
        obs = [summary(g,cols) for g in groups]
        shown = [tuple(int(r[j]) for r in one[start:start+4]) for j in (1,3,5)]
        assert shown[1:]==obs[1:]
        assert all(x==a+b for x,a,b in zip(*obs))
        print(label,"Table1",*shown[0],"S2",*obs[0])
    repeated = [c for _,c in rows if (c[1] or c[2]) and (c[5] or c[6])]
    print("both trauma states, unhealed projectile, both projectile, both embedded",
          len(repeated),sum(c[6] for c in repeated),sum(c[2] and c[6] for c in repeated),
          sum(c[3] and c[7] for c in repeated))
    assert "Cranium" in two[7][0] and "Frontal" in two[8][0]
    cranial = [recover(int(n),p) for n,p in zip(two[3][1:],two[7][1:],strict=True)]
    front = [recover(n,p) if p!="–" else None for n,p in zip(cranial,two[8][1:],strict=True)]
    assert sum(front[2:5])==front[5] and front[1]+front[5]==front[7]
    print("fractures mixed drag puncture perforation PIM embedded traumatic all")
    print("cranial",*cranial)
    print("frontal",*front)
    print("frontal projectile reassignments to lose strict majority",front[5]-front[8]//2)


if __name__=="__main__":
    run()
