"""Read published Table 2. Inputs are article XMLs, no patient records."""
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as ET
import sys

root=Path(sys.argv[1])
raw=(root/'8108392.xml').read_bytes()
assert sha256(raw).hexdigest()=='fc2703912677cc30448afea781e6eae016b1bd81c37c08f0d0c9d5532bb77663'
article=ET.fromstring(raw)
table=article.find(".//table-wrap[@id='tab02']")
rows=[[ ''.join(c.itertext()).strip() for c in tr] for tr in table.iter('tr')]
assert [s.split()[-1] for s in rows[1]]==['better','better','same','worse','worse']
for name,n in [('PHQ-9',465),('BDI-II',468)]:
    j=rows.index([name])
    cells=rows[j+2:j+6]
    assert [s[0].split(',')[0] for s in cells]==['CID decrease','No CID change','CID increase','Disagreement']
    matrix=[[int(s.split()[0]) for s in row[1:]] for row in cells]
    for i,mismatches in enumerate(matrix[3]):
        assert mismatches==sum(row[i] for row in matrix[:3])-matrix[[0,0,1,2,2][i]][i]
    # Direction on global self-report is better / same / worse.
    joint=[[a+b,c,d+e] for a,b,c,d,e in matrix[:3]]
    assert sum(map(sum,joint))==n
    opposite=joint[0][2]+joint[2][0]
    mismatch=sum(matrix[3])
    assert mismatch==n-sum(r[i] for i,r in enumerate(joint))
    best=sum(map(max,joint))
    print(name,joint,'opposite, neutral mismatch, agreed',opposite,mismatch-opposite,n-mismatch)
    print('minimum empirical errors using only change band',n-best,'of',n)
    print('reported worse split by score change',[r[2] for r in joint])
