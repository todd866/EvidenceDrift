"""HAP aggregate audit. Figure 3 labels transcribed visually, no patient records."""
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC5595303.1/'
def read(name,sha):
    b=urlopen(base+name,timeout=30).read()
    assert sha256(b).hexdigest()==sha
    return b
read('pmed.1002385.g003.jpg','1eea29b9eeba3ca025c0287b0e3ec1727b9c3eacc63bfac8b106d0ac83eedecc')
read('pmed.1002385.s013.doc','16bd9dedf7381a2383dbc25458d0fc854fd197295a9fcb26e38c6be0dfd89edb')
t=ET.fromstring(read('PMC5595303.1.xml','0f93f05b68a1c142d76a158c59bd5bbf5631025d86aae8ea3b4855830887250b'))
rows=[[''.join(c.itertext()).strip() for c in r] for r in t.findall('.//table-wrap//tbody/tr')]
for label,counts in [('Recovery:',[33,64]),('Full relapse:',[12,21]),('Partial relapse:',[7,21])]:
    row,=[r for r in rows if r[0].startswith(label)]
    assert [int(c.split()[0]) for c in row[1:3]]==counts
# Conditional early-only fractions given observed early remission.
for n,p,e in [(225,30,8),(213,48,17)]:
    lo=lambda pct: ((2*pct-1)*n+199)//200
    hi=lambda pct: ((2*pct+1)*n)//200
    print(n,'both',lo(p),hi(p),'early only',lo(e),hi(e),
          'conditional bounds',lo(e)/(lo(e)+hi(p)),hi(e)/(hi(e)+lo(p)))
# Generalise the two Lean witnesses to every integer x on this normalized grid.
for x in range(18):
    k=min(8,x)
    a=[[30-(x-k),x-k,0,0],[8-k,k,0,0],[0,0,15,1],[10+x,17-x,0,19]]
    assert all(min(row)>=0 for row in a)
    assert list(map(sum,a))==[30,8,16,46]
    assert list(map(sum,zip(*a)))==[48,17,15,20]
    assert sum(r[1] for r in a[:2])==x
print('always early remitters: usual 8/38, programme 0/38 through 17/38')
