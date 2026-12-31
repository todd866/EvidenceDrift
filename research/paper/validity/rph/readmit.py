"""Screen one total and two arm sizes in a single JATS header. Human review required."""
import csv
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

N = re.compile(r"\bn\s*=\s*(\d(?:[\d,]*\d)?)\b(?!\.\d)",re.I)
TOTAL = re.compile(r"\b(?:total|all|overall|entire|cohort)\b",re.I)


def text(node):
    def content(e):
        yield e.text or ""
        for child in e:
            if child.tag not in ("sup","xref"):
                yield from content(child)
            yield child.tail or ""
    return " ".join("".join(content(node)).split())


def screen(root):
    for i,table in enumerate(root.iter("table-wrap"),1):
        for row in table.findall(".//thead/tr"):
            cells = [text(c) for c in row]
            if any(len(N.findall(c))>1 for c in cells):
                continue
            found = [(c,int(m[1].replace(",",""))) for c in cells if (m:=N.search(c))]
            totals = [n for c,n in found if TOTAL.search(c)]
            if len(found)!=3 or len(totals)!=1:
                continue
            a,b = [n for c,n in found if not TOTAL.search(c)]
            yield i,totals[0],a,b,a+b-totals[0]
            break



def additive(root, *, coverage=False):
    """Repeated total = a + b in contiguous count columns, with an exception."""
    for i,tb in enumerate(root.iter("table-wrap"),1):
        rows = tb.findall(".//tbody/tr")
        for start in (1,2):
            cells = []
            for j,r in enumerate(rows,1):
                line = [text(c) for c in r]
                hits = [re.match(r"^(\d[\d,]*)\s*\(\s*\d+(?:\.\d+)?\s*%?\s*\)",v) for v in line[start:start+3]]
                if len(hits)!=3 or not all(hits):
                    continue
                a,b,c = [int(m[1].replace(",","")) for m in hits]
                if a and b and c:
                    cells.append((j,a,b,c,b+c-a))
            exact = sum(v[-1]==0 for v in cells)
            if exact>=4 and exact*4>=len(cells)*3:
                if coverage:
                    yield i,start,len(cells),exact
                    continue
                for j,a,b,c,d in cells:
                    if d:
                        yield i,j,a,b,c,d


def replay(base):
    with Path(__file__).with_name("readmit.csv").open() as f:
        for rec in csv.DictReader(f):
            code = rec["pmcid"]
            if rec["rows"] == "unavailable":
                continue
            root = ET.parse(base/(code+".xml"))
            actual = list(screen(root))
            if encode(additive(root, coverage=True))!=rec["coverage"]:
                raise ValueError(code)
            if encode(actual)!=rec["rows"] or encode(additive(root))!=rec["body"]:
                raise ValueError((code,actual))


def encode(rows):
    return "|".join("/".join(map(str,r)) for r in rows) or "no_match"


if __name__ == "__main__":
    replay(Path(sys.argv[1]))
