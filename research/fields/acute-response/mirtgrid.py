"""Figure 1 aggregate bounds. Requires PyMuPDF. No participant file is generated."""
from hashlib import sha256
from pathlib import Path
import sys
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import pymupdf

def get(name,ext,pin):
    stem=name if ext=='xml' else 'PMC13276756.1'
    url=f'https://pmc-oa-opendata.s3.amazonaws.com/{stem}/{stem}.{ext}'
    b=(Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(b).hexdigest()==pin
    return b
def words(name,pin):
    return ' '.join(' '.join(ET.fromstring(get(name,'xml',pin)).itertext()).split())
paper=words('PMC13276756.1','3e893b0e6d10ec70f0b03d977f643bd83c810addae2f639896817ff356d07949')
old=words('PMC4140511.1','d59006da2aa49a1b84b2601c3762dd4d3dddb0a11fe949150c4f799082817b1d')
assert '≥70.47' in old
for s in ['228 subjects','median 67.9','≥67','8–14: mild','14 to 18 HDRS','25152656',
          'intensity corresponding to the number','median imputation','remaining 903',
          '1.17 points','0.0442','0.840','0.891']:
    assert s in paper,s
pdf=get('mirt.pdf','pdf','3de0ecdc2fe1b728f607e275a8d64208def83ecf68695c19ee98ab244b1797da')
doc=pymupdf.open(stream=pdf,filetype='pdf')
paths=doc[2].get_drawings()
def mid(r):return ((r.x0+r.x1)/2,(r.y0+r.y1)/2)
# Axes read visually on page 3. Recover actual centres from long grid lines.
vertical=sorted(set(round(mid(z['rect'])[0],3) for z in paths if
    z['rect'].height>210 and .50<z['rect'].width<.56 and 116<z['rect'].x0<459))
horizontal=sorted(set(round(mid(z['rect'])[1],3) for z in paths if
    z['rect'].width>399 and .50<z['rect'].height<.56 and 280<z['rect'].y0<440))
print('major grid centres',vertical,horizontal)
x0,dx=118.12,8.464
y100,dy=281.096,1.96395
for k in range(5):
    assert any(abs(v-(x0+10*k*dx))<.015 for v in vertical)
    assert any(abs(v-(y100+20*k*dy))<.015 for v in horizontal)
def score(raw):return (raw-14)*100/56
assert [j for j in range(14,71) if 67<=score(j)<70.47]==[52,53]
# The flattened circles consist of a core and a wider ring, sometimes clipped.
# Keep one vote per position even if many participants coincide.
marks=[]
for z in paths:
    r=z['rect']
    if (z['fill'] and 1.30<r.width<2.50 and 1<r.height<2.5
            and sum(v[0]=='c' for v in z['items'])>=2):
        marks.append((*mid(r),r.width))
def hit(k,j,tol):
    x=x0+k*dx
    y=y100+(100-score(j))*dy
    sizes=[w for a,b,w in marks if max(abs(a-x),abs(b-y))<tol]
    return any(w<1.65 for w in sizes) and any(w>2 for w in sizes)
for tol in [.20,.30,.41,.50]:
    band=[sum(hit(k,j,tol) for k in range(8)) for j in (52,53)]
    boundary=sum(hit(14,j,tol) for j in range(14,71))
    print(tol,band,boundary)
    if tol==.41:
        assert band==[5,6] and boundary==22
        # At least half are at or below the median. The six higher marks are
        # disjoint from that half and still below the stricter threshold.
        assert score(53)-tol/dy>67.95 and score(53)+tol/dy<70.47
        assert score(52)-tol/dy>67
        print('minimum switches',sum(band),'of 228',100*sum(band)/228)
        print('minimum at 67',114,'maximum at 70.47',114-band[1])
# With half-integer raw sums and conventional sample median, its unique raw value is 52.
assert [i/4 for i in range(56,281) if 67.85<=score(i/4)<67.95]==[52]
