"""Table 1, PMC9192405. A state is a histogram, never a patient identifier."""
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from scipy.stats import mannwhitneyu, fisher_exact
import numpy as np
from scipy.special import ndtr
from spine_counts import partitions
MIS=((8,21,11),(10,3,3),(12,24,23))
OPEN=((4,1,1),(6,2,1),(8,14,20),(10,1,2),(12,8,17),(16,1,0))



def patterns(arm, affected):
    states = {()}
    for size, n, bad in arm:
        block = [v for k in range(min(n,bad)+1) for v in partitions(bad,k,size)]
        states = {tuple(sorted(a+b,reverse=True)) for a in states for b in block
                  if len(a)+len(b) <= affected}
    n = sum(group[1] for group in arm)
    return sorted(v+(0,)*(n-affected) for v in states if len(v) == affected)



def rank_test(xs,ys,correction=0):
    n, m = len(xs[0]), len(ys[0])
    # Double midranks. The pooled tie correction varies by histogram pair.
    width = max(max(xs)[0],max(ys)[0])+1
    def freq(vs):
        return np.array([np.bincount(v,minlength=width) for v in vs])
    x,y = freq(xs),freq(ys)
    u2 = x @ (2*y.cumsum(axis=1)-y).T
    t = x[:,None,:]+y[None,:,:]
    tie = (t**3-t).sum(axis=2)
    sd = np.sqrt(n*m/12*(n+m+1-tie/((n+m)*(n+m-1))))
    return 2*ndtr(-np.maximum(0,abs(u2-n*m)-correction)/(2*sd))


def check_source():
    url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9192405.1/PMC9192405.1.xml"
    with urlopen(url, timeout=25) as response:
        doc = ET.fromstring(response.read())
    def text(node):
        return " ".join("".join(node.itertext()).split())
    tab, = [t for t in doc.findall(".//table-wrap") if "Patients needing revision" in text(t)]
    rows = [[text(c) for c in r] for r in tab.findall(".//tr")]
    sizes = [int(s.split()[0]) for s in rows[1][:-1]]
    for i, (arm, affected) in enumerate([(MIS, 20), (OPEN, 16)]):
        observed = []
        for size, cell in zip(sizes, rows[3+i][1:-1], strict=True):
            if cell == "–":
                continue
            total, bad = map(int, cell.split()[0].split("/"))
            if total % size:
                raise ValueError("noninteger construct count")
            observed.append((size, total//size, bad))
        if tuple(observed) != arm or int(rows[9+i][3].split()[0]) != affected:
            raise ValueError("table mapping changed")
    if not all(s in text(doc) for s in ("Mann–Whitney U test", "0.095", "0.083")):
        raise ValueError("check method and target P values")


def evaluate():
    sizes = [[s for s,n,_ in group for _ in range(n)] for group in (MIS, OPEN)]
    print("size calibration", [float(mannwhitneyu(*sizes, use_continuity=k).pvalue)
                               for k in (False, True)])
    for a,b,n,m in [(37,41,486,250), (20,16,48,27), (1,2,48,27), (2,6,26,21)]:
        print(a, b, float(fisher_exact([[a,n-a],[b,m-b]]).pvalue))
    x, y = patterns(MIS, 20), patterns(OPEN, 16)
    for correction in (0, 1):
        p = rank_test(x, y, correction)
        i,j = np.where((p >= .0945) & (p < .0955))
        print(len(x), len(y), correction, len(i), float(p.min()), float(p.max()))
        for threshold in (2, 3):
            delta = [(27*sum(k >= threshold for k in x[a]) -
                      48*sum(k >= threshold for k in y[b]),
                      max(x[a][0], y[b][0])) for a,b in zip(i,j)]
            print(threshold, min(delta)[0], max(delta)[0],
                  min((cap for d,cap in delta if d>0), default=None))


if __name__ == "__main__":
    check_source()
    evaluate()
