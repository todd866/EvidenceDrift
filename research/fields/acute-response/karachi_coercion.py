"""Exact aggregate constraints for the Karachi Admission Experience Survey."""
from math import comb, sqrt, erfc
from urllib.request import urlopen
from hashlib import sha256
from xml.etree import ElementTree as ET
from pathlib import Path
import sys

url='https://pmc-oa-opendata.s3.amazonaws.com/PMC6734997.1/PMC6734997.1.xml'
raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=30).read()
assert sha256(raw).hexdigest()=='41938e0b1c818bd4b59b96ae5cb63411183e7cebb7b73ac36a660391aa53f539'
root=ET.fromstring(raw)
def clean(e):
    return ' '.join(''.join(e.itertext()).split())
body=clean(root.find('body'))
for phrase in ['70% of the sample','3.06 (2.09)','1.75 (0.53)','44% of involuntary and 41% of voluntary','41% of involuntary and 21% of voluntary']:
    assert phrase in body
table=root.findall('.//table-wrap')[1]
groups={}
for row in table.findall('.//tr'):
    cells=[clean(c) for c in row.findall('td')]
    if not cells: continue
    if len(cells)<3 or not cells[1]:
        name=cells[0]
        groups[name]=[]
    else:
        groups[name].append(tuple(int(c.split()[0]) for c in cells[1:3]))
groups={k:v for k,v in groups.items() if v}
assert len(groups)==7 and all(tuple(map(sum,zip(*g)))==(33,54) for g in groups.values())
assert groups['Nature of admission']==[(6,47),(27,7)]
print(groups)
def unique(n,p,tolerance=1):
    x,=[i for i in range(n+1) if abs(100*i-n*p)*2<n*tolerance]
    return x
assert all(abs(100*i-53*41)*2>=53 for i in range(54))
# Allow a full percentage point for PES to include 22/53.
for p,q in [(41,21),(44,41)]:
    a,c=unique(34,p),unique(53,q,2 if q==41 else 1)
    k=a+c
    def ways(i):return comb(34,i)*comb(53,k-i)
    fisher=sum(ways(i) for i in range(max(0,k-53),min(34,k)+1) if ways(i)<=ways(a))/comb(87,k)
    chi=87*(53*a-34*c)**2/(34*53*k*(87-k))
    print('high counts',a,c,'two-sided Fisher',fisher,'Pearson',erfc(sqrt(chi/2)))
print('PES minimum population SD',sqrt((50+9*4+28*9)/87-(152/87)**2))

# Enumerate PCS totals, conditional on complete integer responses and Table 2.
# 33 low (0,1), 54 high (2..5), 266 total points from rounded mean.
assert [s for s in range(436) if abs(100*s-306*87)*2<87]==[266]
for den in (86,87):
    valid=[]
    for ones in range(34):
        for twos in range(55):
            for threes in range(55-twos):
                fives=266-ones-2*twos-3*threes-4*(54-twos-threes)
                fours=54-twos-threes-fives
                if min(fours,fives)<0:continue
                h=(33-ones,ones,twos,threes,fours,fives)
                ss=87*sum(i*i*j for i,j in enumerate(h))-266**2
                if 417**2*87*den<=40000*ss<419**2*87*den:valid.append(h)
    print('denominator',den,'histograms',len(valid))
    if valid:
        print('twos range',min(h[2] for h in valid),max(h[2] for h in valid))
        print('witnesses',min(valid,key=lambda h:h[2]),max(valid,key=lambda h:h[2]))
    assert (min(h[2] for h in valid),max(h[2] for h in valid))==(0,8)
    def possible_sq(total,sd):
        return [q for q in range(87*25+1) if (q-total)%2==0 and
                (2*sd-1)**2*87*den<=40000*(87*q-total**2)<(2*sd+1)**2*87*den]
    assert min(possible_sq(266,209))>=1186
    print('PES squared totals',possible_sq(152,53))
    assert possible_sq(152,53)==[290]
assert [s for s in range(262) if abs(100*s-175*87)*2<87]==[152]
