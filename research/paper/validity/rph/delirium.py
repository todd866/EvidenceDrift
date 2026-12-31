"""Australian ANZHFR supplementary reports. Only public aggregate chart geometry."""
from collections import Counter
import csv
import hashlib
from pathlib import Path
import re
import sys

SOURCES = {
    2024: ("https://anzhfr.org/wp-content/uploads/2024/09/ANZHFR-2024-Annual-Report_Supplementary-E-REPORT_FINAL-1.pdf", "a2c490d84f9d3fc6d399cf66a084cbd478d3d8118342b825bf1c8848fb3ae13f"),
    2025: ("https://anzhfr.org/wp-content/uploads/2025/09/ANZHFR-2025-Annual-Report_Supplementary-eREPORT.pdf", "2fdaa0c4708eeab932e352fa447b273b8437519dd5e9b65f8e80c694a1fb7dd4"),
    2026: ("https://anzhfr.org/wp-content/uploads/2026/09/ANZHFR-2026-Annual-Report-Supplementary-Report.pdf", "2abf37e6ffa0baf2bfcef78a8c149b8e666845b961646307c6ca20edee3b6273"),
}
PAGES = [(2024,70,"post"),(2025,28,"pre"),(2025,66,"post"),(2026,38,"pre"),(2026,98,"post")]
COLOURS = {(0,.65,.89):0,(.69,.77,.83):1,(.04,.23,.43):2,(.35,.49,.59):2}


def extract(page, year, stage, verify=False):
    # The last two fills are collapsed as the legend changes in 2026.
    segments = [(v["rect"],COLOURS[tuple(round(x,2) for x in v["fill"])])
                for v in page.get_drawings() if v["fill"] and 1.4<v["rect"].height<6
                and v["rect"].width>0 and tuple(round(x,2) for x in v["fill"]) in COLOURS]
    left,right = [Counter(round(getattr(r,j),2) for r,c in segments).most_common(1)[0][0]
                  for j in ("x0","x1")]
    start = max(r.y0 for r in page.search_for("Aus Avg"))
    labels = [(s,(y+yy)/2) for x,y,xx,yy,s,*_ in page.get_text("words")
              if y>start+3 and y<778 and 39<x<left and re.fullmatch("[A-Z][A-Z0-9]{2}",s)]
    labels.append(("AUS",start+3.4))
    if len(set(k for k,y in labels))!=len(labels):
        raise ValueError("duplicate label")
    if verify:
        import pymupdf, numpy as np
        pix = page.get_pixmap(matrix=pymupdf.Matrix(5,5),alpha=False)
        rgb = np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,3)
    for k,mid in labels:
        bars = sorted([(r.x0,r.x1,c) for r,c in segments if abs((r.y0+r.y1)/2-mid)<1.8])
        if not bars or abs(bars[0][0]-left)>.1 or abs(bars[-1][1]-right)>.1:
            raise ValueError((year,k,mid,bars))
        if any(abs(a[1]-b[0])>.1 or a[2]>b[2] for a,b in zip(bars,bars[1:])):
            raise ValueError((k,bars))
        parts = [sum(b-a for a,b,c in bars if c==j) for j in range(3)]
        if verify:
            # Independently classify the rendered horizontal line by nearest legend colour.
            y = int(5*(mid+.45))
            scan = rgb[y,round(5*left):round(5*right)].astype(float)/255.
            colours = np.array(list(COLOURS))
            idx = ((scan[:,None,:]-colours)**2).sum(axis=2).argmin(axis=1)
            bands = np.minimum(idx,2)
            # Remove thin grid lines crossing a bar, then locate the two transitions.
            smoothed = np.median(np.lib.stride_tricks.sliding_window_view(
                np.pad(bands,7,mode="edge"),15),axis=1).astype(int)
            shares = np.bincount(smoothed,minlength=3)/len(idx)
            if np.max(np.abs(shares - np.array(parts)/sum(parts)))>(.0055 if k=="AUS" else .0025):
                raise ValueError((year,k,mid,shares,parts))
        yield (year-1,stage,k,*(f"{v*100/sum(parts):.3f}" for v in parts))


def read(base, verify=False):
    import pymupdf
    for year,n,stage in PAGES:
        path = base/f"anz-{year}.pdf"
        if hashlib.sha256(path.read_bytes()).hexdigest()!=SOURCES[year][1]:
            raise ValueError(path)
        with pymupdf.open(path) as doc:
            yield from extract(doc[n-1],year,stage,verify)

from itertools import combinations


def panel(rows,year,stage="post"):
    return {k:tuple(map(float,x)) for y,s,k,*x in (r[:6] for r in rows) if int(y)==year and s==stage and k!="AUS"}


def limits(row,delta=100):
    neg,pos,missing = row
    if not neg+pos:
        return 0.,100.
    rate = 100*pos/(neg+pos)
    return (pos+missing*max(0,rate-delta)/100,
            pos+missing*min(100,rate+delta)/100)


def order(x,y,pad):
    if x[0]>y[1]+2*pad:
        return 1
    if y[0]>x[1]+2*pad:
        return -1
    return 0


def pairs(sites,delta=100,pad=.25):
    intervals = {k:limits(v,delta) for k,v in sites.items()}
    return Counter(order(a,b,pad) for a,b in combinations(intervals.values(),2))


def flips(sites,pad=.25):
    return [(a,b) for (a,x),(b,y) in combinations(sites.items(),2)
            if order((x[1],)*2,(y[1],)*2,pad)*order(limits(x,0),limits(y,0),pad)==-1]

def structure(sites,delta=100,pad=.25):
    ranges = [limits(v,delta) for v in sites.values()]
    # Require a shared open interval, eroded at both ends by pad.
    edges = sorted((x+pad,y-pad) for x,y in ranges if x+pad<y-pad)
    best = max(((sum(a<=x<b for a,b in edges),x) for x,_ in edges),default=(0,0))
    chain = []
    for a,b in sorted(ranges,key=lambda r:r[1]):
        if not chain or a>chain[-1][1]+2*pad:
            chain.append((a,b))
    return best,len(chain)

def volumes(base):
    import pymupdf
    with pymupdf.open(base/"anz-2026.pdf") as doc:
        labels = doc[6].get_text().splitlines()
    return {s:int(v) for s,v in zip(labels,labels[1:]) if re.fullmatch("[A-Z][A-Z0-9]{2}",s)
            and v.isdigit()}


def reversible(sites,delta=100,pad=.25):
    return sum(a[1]>b[0]+2*pad and b[1]>a[0]+2*pad for a,b in
               combinations([limits(v,delta) for v in sites.values()],2))


def build(base,verify=True):
    rows = list(read(base,verify))
    n = volumes(base)
    if n.keys()!=panel(rows,2025).keys():
        raise ValueError("2025 chart and hospital index differ")
    yield ("year","stage","site","negative","identified","unresolved","annual_records")
    for row in rows:
        yield (*row,n.get(row[2],"") if row[0]==2025 else "")


def stored():
    with Path(__file__).with_name("delirium.csv").open() as f:
        return list(csv.reader(f))[1:]


if __name__=="__main__":
    csv.writer(sys.stdout,lineterminator="\n").writerows(build(Path(sys.argv[1])))
