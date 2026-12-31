"""Compare rendered statewide labels, independent marker positions and summary tables."""
import hashlib
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

pdf=Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e78be31e8a51423942894c85cf7f8bc040da78be0873746d3b279d3ef726fbec'
# Tenths of a percentage point. Order within age = follow-up, response,
# remission at six months, then the same three at twelve months.
# Statewide column numbers manually inspected at 1120 px, pages 45–50.
printed=[444,473,101,101,174,179,389,454,69,70,136,142]
# Pages 51–52 by row, excluding White and non-Hispanic (no snapshot).
summary=[
 [473,438,390,445,431,392,418],
 [179,152,135,143,131,146,150],
 [101,83,74,88,60,89,86],
 [444,429,359,416,386,354,382],
 [174,162,122,158,108,120,145],
 [101,82,67,89,55,89,81],
 [454,405,279,308,411,None,390],
 [142,152,95,91,107,None,123],
 [70,80,50,35,51,None,56],
 [389,407,282,325,410,None,374],
 [136,144,104,95,138,None,135],
 [69,64,63,39,56,None,61]]
for offset in [0,6]:
    block=[row[0] for row in summary[offset:offset+6]]
    assert printed[offset:offset+6]==[block[i] for i in [3,0,5,2,4,1]]
counts=np.zeros(4,dtype=int)
for page in range(45,51):
    raw=subprocess.check_output(['pdftoppm','-f',str(page),'-l',str(page),
        '-singlefile','-scale-to','1120','-png',str(pdf)])
    a=np.asarray(Image.open(io.BytesIO(raw)).convert('RGB'),dtype=int)
    r,g,b=a[:,205:664].transpose(2,0,1)
    y,x=np.where((r>220)&(g>135)&(g<205)&(b<70))
    dots=[x[i].mean()+205 for i in np.split(np.arange(len(y)),np.where(np.diff(y)>2)[0]+1) if len(i)>20]
    assert len(dots)==(12 if page==49 else 18)
    # Zero from first bar edge. Scale from separate adolescent screening 92% marker.
    r,g,b=a[150:165,175:630].transpose(2,0,1)
    zero=np.where((r<95)&(g>100)&(g<165)&(b>90))[1].min()+175
    marks=920*(np.array(dots[4:10]+dots[12:])-zero)/(dots[10]-zero)
    assert len(marks)==sum(row[page-44] is not None for row in summary)
    err=[]
    bars=[]
    for i,m in enumerate(marks):
        ref,value=summary[i][0],summary[i][page-44]
        idx=i+4 if i<6 else i+6
        row_y=[int(round(y[j].mean())) for j in np.split(np.arange(len(y)),np.where(np.diff(y)>2)[0]+1) if len(j)>20][idx]
        r,g,b=a[row_y-7:row_y+8,zero:664].transpose(2,0,1)
        end=np.where((r<95)&(g>100)&(g<165)&(b>90))[1].max()+1
        if i==6: value={45:449,46:309,47:368,48:459,50:417}[page]
        bars.append(abs(920*end/(dots[10]-zero)-value)/10)
        label=printed[i]
        err.append(abs(m-ref)/10)
        reverse=(value-ref)*(value-label)<0
        counts+=[1,label!=ref,reverse,reverse and min(abs(value-ref),abs(value-label))>1]
        if reverse:
            print('page, row, group, label, reference',page,i+1,value,label,ref)
    print('page, max marker deviation pp',page,round(max(err),3))
    print("max bar deviation pp",round(max(bars),3))
    assert max(bars)<0.5
    assert max(err)<0.5
print('cells, differences, strict reversals, rounding-separated reversals',*counts)

# Page 37 vs p52, assuming ordinary unweighted rates using p37 N.
def feasible(n,t):
    return [k for k in range(n+1) if abs(2000*k-2*t*n)<=n]
for n,chart,table in [(486,449,405),(863,309,279),(231,368,308),(412,459,411),
                      (12800,477,468),(1270,417,390),(14159,465,457)]:
    print(n,chart,table,len(feasible(n,chart)),len(feasible(n,table)))
