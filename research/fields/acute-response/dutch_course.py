"""Compare Dutch Table 19.3 HTML (argv 1) with review Table 2 and J.1 PDF (argv 2)."""
import hashlib, html, re, subprocess, sys
from pathlib import Path

def clean(s):
    return " ".join(html.unescape(re.sub("<[^>]+>", " ", s)).split())

tables = re.findall(r"<table\b.*?</table>", Path(sys.argv[1]).read_text(), re.S)
table, = [t for t in tables if "Vervolgbehande-ling" in clean(t) and "Uitval" in clean(t)]
assert hashlib.sha256(clean(table).encode()).hexdigest() == "8064adabcd337ece430c1558faa361100ba680c3b156da024cf8895467b99e11"
pdf = Path(sys.argv[2])
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == "42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba"
page = subprocess.check_output(["pdftotext","-f","89","-l","89","-layout",str(pdf),"-"], text=True)
lower = [re.findall(r"(\d+\.\d+) \[(\d+\.\d+);",line) for line in page.splitlines()]
lower = [r for r in lower if len(r)==7]
upper = [re.findall(r"(\d+\.\d+)\]",line) for line in page.splitlines()]
upper = [r for r in upper if len(r)==7]
assert len(lower)==len(upper)==8
codes = {"Combinatie":"C","Naturalistisch":"N","Psychotherapie":"P","Farmacotherapie":"M"}
order = ["CC","CN","PP","PN","MM","MN","standard","placebo"]
# Manual Table 2 transcription, keyed by initial and subsequent care.
# Response then all-cause dropout. C combination, P psychotherapy, M medication.
source = {
 ("CC","PN"):((1.59,.91,2.76),(1.31,.68,2.51)),
 ("CC","PP"):((1.65,1.04,2.61),(.95,.57,1.58)),
 ("CN","PN"):((1.08,.74,1.56),(.68,.44,1.07)),
 ("CN","PP"):((1.12,.62,2.03),(.50,.25,.97)),
 ("CC","MN"):((2.64,1.46,4.76),(1.43,.75,2.75)),
 ("CC","MM"):((2.52,1.66,3.85),(.68,.43,1.07)),
 ("CN","MN"):((1.80,1.21,2.67),(.75,.48,1.16)),
 ("CN","MM"):((1.72,1.04,2.84),(.35,.20,.64))}
seen = set()
for row in re.findall("<tr.*?</tr>",table,re.S):
    cells = [clean(c) for c in re.findall("<t[dh].*?</t[dh]>",row,re.S)]
    if cells in (["Respons"],["Uitval"]):
        k = int(cells[0]=="Uitval")
    if len(cells)!=6 or cells[0] not in codes:
        continue
    key = "".join(codes[c] for c in cells[:4])
    pair = key[:2],key[2:]
    main = tuple(map(float,re.findall(r"\d+\.\d+"," ".join(cells[4:]).replace(",","."))))
    assert source[pair][k]==main
    seen.add((pair,k))
    i,j = map(order.index,pair)
    r,c = (i,j-1) if k else (j,i)
    narrow = tuple(map(float,(*lower[r][c],upper[r][c])))
    assert narrow[1] < 1 < narrow[2]
    print(k,pair,main,narrow)
assert len(seen)==16
