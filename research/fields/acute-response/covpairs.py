"""Coventry et al 2014, S1 and S2. Optional arguments are the two TIFF files."""
import hashlib
import io
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.stats import spearmanr

# S2 order, S1 row (1-based, zero if absent), RR and limits x100.
pairs = """Adler04 1 124 102 151
Araya03 2 232 178 302
Blanchard95 4 313 123 792
Bogner08 5 230 132 402
Bogner10 6 600 198 1818
Bogner12 7 278 186 415
Bruce04 8 163 121 220
Capoccia04 10 104 79 136
Chaney11 11 155 119 202
Ciechanowski04 13 138 41 466
Cole06 15 114 69 190
Davidson13 17 139 96 202
Dietrich04 18 108 72 161
DwightJohnson10 20 203 143 287
Ell08 23 365 232 576
Ell10 24 218 168 284
Finley03 25 127 98 164
Fortney07 26 110 89 134
Fritsch07 27 283 207 387
Gensichen09 28 100 86 117
Gjerdingen08 29 169 110 260
Hedrick03 30 122 87 172
Huffman11 31 755 386 1478
Hunkeler00 33 103 83 128
Katon96a 36 172 114 260
Katon96b 37 110 73 165
Katon99 38 143 113 180
Katon01 39 123 105 144
Katon04 40 143 114 180
Katon10 41 293 211 405
Katzelnick00 42 375 273 515
Landis07 44 418 51 3456
Ludman07a 46 225 62 810
Ludman07b 47 208 57 755
Ludman07c 48 208 57 755
Mann98 49 97 86 108
McCusker08 50 103 59 177
McMahon07 51 284 135 599
Morgan13 53 165 104 263
Pyne11 57 113 93 138
Richards12 60 119 105 136
Rojas07 61 332 180 614
Rollman09 62 160 112 228
Ross08 63 180 83 391
Simon00a 67 175 119 257
Simon04a 69 132 100 175
Simon04b 70 122 92 163
Simon11 71 133 111 160
Smit05a 72 104 69 156
Smit05b 73 120 78 186
Smit05c 74 73 43 125
Strong08 75 192 140 263
Swindle03 76 103 49 215
Unutzer02 78 132 121 143
Vera10 79 123 86 177
Wells00a 81 161 123 212
Wells00b 82 122 92 162
Wilkinson03 0 91 56 147"""
names, idx, rr, lo, hi = zip(*(line.split() for line in pairs.splitlines()))
idx = np.array(idx, int)
rr, lo, hi = np.array([rr, lo, hi], float)/100
assert len(set(idx)) == len(names) == 58


def intervals(i, sha, left, right, top, bottom, start, stop, null):
    url = f"https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0108114.s00{i}&type=supplementary"
    raw = Path(sys.argv[i]).read_bytes() if sys.argv[1:] else urllib.request.urlopen(url, timeout=45).read()
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError("Check source version before digitising")
    im = np.asarray(Image.open(io.BytesIO(raw)).convert("L"))
    ys = np.where(im[top:bottom, left:right].min(axis=1)<170)[0]+top
    groups = np.split(ys, np.where(np.diff(ys)>3)[0]+1)
    ends = []
    for g in groups:
        y = round(g.mean())
        black = im[y-3:y+4,start:stop].min(axis=0)<100
        xs = np.where(black)[0]+start
        # Ignore isolated vertical null and summary lines.
        runs = np.split(xs, np.where(np.diff(xs)>1)[0]+1)
        run = max(runs, key=len)
        ends.append([run[0]-null, run[-1]-null])
    return np.asarray(ends)


s = intervals(1, "0079db72baeb74fdecf0d93b19e5ec539267bc5f36a38db93bceeee3e93dea4a",
              63,152,80,1251,160,605,420)/132
m = intervals(2, "69631226fa458da73b17fa9b652270cb3c7a140e255efdebfe7492f7613c1a6f",
              73,218,99,1145,260,718,482)/64
assert (len(s),len(m)) == (84,58)
assert np.abs(m-np.log(np.column_stack((lo,hi)))).max() < .03
assert np.abs(m.mean(axis=1)-np.log(rr)).max() < .03


def dl(est, se):
    w = se**-2
    q = np.sum(w*(est-np.average(est,weights=w))**2)
    df = len(est)-1
    tau2 = max(0,(q-df)/(w.sum()-w@w/w.sum()))
    w = 1/(se**2+tau2)
    return np.average(est,weights=w)+np.array([0,-1,1])*1.96/np.sqrt(w.sum()), 100*(1-df/q)


log_rr, se = np.log(rr), np.log(hi/lo)/3.92
for use in [idx>=0,idx>0]:
    effect, het = dl(log_rr[use], se[use])
    print("medication", use.sum(), np.exp(effect), het)
print("symptoms",dl(s.mean(axis=1), (s[:,1]-s[:,0]+1/132)/3.92))
# Match by printed author/year/suffix. Restrict to matched rows from here.
a = s[idx[:-1]-1]
b = a.mean(axis=1)
med = rr[:-1]
higher = med>1
clear = lo[:-1]>1
for mask in [higher,clear,med>=2]:
    print("more use, worse point, CI upper below zero by >2 pixels, ambiguous near zero",
          mask.sum(),sum(mask & (b>0)),sum(mask & (a[:,1]<-2/132)),sum(mask & (abs(a[:,1])<=2/132)))
    print("worse",np.array(names[:-1])[mask & (b>0)])
    print("border",np.array(names[:-1])[mask & (abs(a[:,1])<=2/132)])
print("rank association",spearmanr(med,-b).statistic)

from zipfile import ZipFile
from xml.etree import ElementTree as ET
from collections import Counter
url3 = "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0108114.s003&type=supplementary"
raw = Path(sys.argv[3]).read_bytes() if sys.argv[1:] else urllib.request.urlopen(url3, timeout=45).read()
assert hashlib.sha256(raw).hexdigest() == "ab8871673ab4dc9a91be289f80d62279dad17d9bfd41252c88574644721654a7"
doc = ET.fromstring(ZipFile(io.BytesIO(raw)).read("word/document.xml"))
rows = [["".join(t.text or "" for t in c.findall(".//{*}t")).strip()
         for c in r.findall("{*}tc")] for r in doc.findall(".//{*}tr")]
counts = Counter(tuple(r[-2:]) for r in rows if r[0] != "Study")
assert counts == {("Yes","Yes"):55, ("Yes","No"):24, ("No","Yes"):1}
print("S1 table",counts)
assert sum(higher)==54 and sum(clear)==30 and sum(clear & (b>0))==1
assert np.min(abs(b[clear]))>1/132
# Sensitivity to excluding all a/b/c-labelled multi-arm rows.
single = np.array([n[-1].isdigit() for n in names[:-1]])
print("no letter suffix", sum(clear & single), sum(clear & single & (b>0)))
print("within 2 pixels of null",np.array(names[:-1])[abs(b)<=2/132])
# Gjerdingen follow-up. Compute aggregate implications without matching individuals.
from scipy.stats import fisher_exact
sd = np.sqrt((15*7.3**2+17*6.5**2)/32)
print("RR, SMD", (15/16)/(10/18), (9-7.6)/sd)
print("Fisher",fisher_exact([[15,1],[10,8]]).pvalue,fisher_exact([[7,9],[5,13]]).pvalue)
for i,j in [(15,10),(7,5)]:
    print("full cohort difference range",i/19-(j+2)/20,(i+3)/19-j/20)
print("joint event lower contrast among responders",6/16-5/18)
print("joint event lower contrast all assigned",6/19-7/20)
