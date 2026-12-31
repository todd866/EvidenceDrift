"""Trace PLOS e1002371 into OSF 4q53c and screen follow-up sensitivity."""
import sys, hashlib, datetime, math, collections
from pathlib import Path
from xml.etree import ElementTree as ET
import openpyxl
import numpy as np
from scipy.optimize import minimize_scalar

def check(idx,sha):
    p=Path(sys.argv[idx])
    if hashlib.sha256(p.read_bytes()).hexdigest()!=sha:
        raise ValueError("Version changed")
    return p
book=check(1,"9f80f58ed472ae22b79172bfe50e6c3afb1196089fbd56fda0d32450bbbc56ab")
article=check(2,"3301b21d85be8d572dd54fe83868aee228001cdaef32163b3ac1856e7d06ae3a")
check(3,"733a7171b339987ce031917a5df58b28c138c0c48c17c85add9d60d40ff73211")
sheet=openpyxl.load_workbook(book,read_only=True,data_only=True).active
r=list(sheet.rows)
dates=[(row[0].value,c) for row in r[10:] for c in row if isinstance(c.value,datetime.datetime)]
print("Dates by study",collections.Counter(k for k,c in dates))
print("Headers",set(r[9][c.column-1].value for k,c in dates))
assert [r[28][j].value for j in (88,89,92,93)]==[60,168,102,175]
table=list(ET.parse(article).iter("table"))[2]
rows=[[''.join(x.itertext()).strip() for x in row] for row in table.iter("tr")]
# Check the display against the source. No inference of missing decimals elsewhere.
for i,base in enumerate([0,8,4,12,15],19):
    assert r[i][0].value=="Bryant 2017"
    for j,offset,arm in [(104,3,2),(108,4,2),(118,3,3)]:
        c=r[i][j]
        if not isinstance(c.value,datetime.datetime): continue
        assert c.number_format==r"d\.m"
        val=float(f"{c.value.day}.{c.value.month}")
        assert val==float(rows[base+offset][arm].split()[0])
    if i==23: continue
    x,s,n,y,t,m=[r[i][j].value for j in (108,109,110,122,123,124)]
    x=float(f"{x.day}.{x.month}")
    sd=math.sqrt(((n-1)*s*s+(m-1)*t*t)/(n+m-2))
    print(i+1,"endpoint d",(x-y)/sd)
# SM3, page 20. Transcription of all general distress lines in figure order.
forest=np.array([[-.82,-1.06,-.59],[-.82,-1.34,-.29],[-.60,-.92,-.29],
    [-.56,-.87,-.26],[-.43,-.78,-.08],[-.30,-.49,-.10],[-.18,-.36,.01],
    [-.14,-.72,.44],[.36,-1.35,2.07]])
def pool(data):
    y,lo,hi=data.T
    v=((hi-lo)/3.92)**2
    def loss(tau2):
        w=1/(v+tau2)
        mu=np.average(y,weights=w)
        return np.log(v+tau2).sum()+np.log(w.sum())+np.sum(w*(y-mu)**2)
    tau2=minimize_scalar(loss,bounds=(0,10),method="bounded").x
    w=1/(v+tau2)
    mu=np.average(y,weights=w)
    half=1.96/np.sqrt(w.sum())
    return np.round([mu,mu-half,mu+half,tau2],4)
print("all",pool(forest),"omit Nairobi",pool(np.delete(forest,5,axis=0)))
for i in range(len(forest)):
    print("omit",i+1,pool(np.delete(forest,i,axis=0)))
