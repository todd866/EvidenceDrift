"""Table-level reanalysis. Supply a folder containing the three frozen sources."""
import hashlib,math,sys
from pathlib import Path
from psych_reader import tables
from xml.etree import ElementTree as ET

digests={
'ect.xml':'622b470c6ba691118f48fcbf05071cc1b329b55ca73f1ad26c47c256f972486f',
'sup.docx':'2a5b29306a41f5d1d59af94e8f90bc0ba9fba9c66de6df4a2426e816e6fb399e',
'panda.xml':'75616dfa66efb2579164748d3284aaa02182aab23520c4fb6f667669535e7209'}

def interval(k,n):
    p=k/n
    z=1.959963984540054
    mid=(p+z*z/(2*n))/(1+z*z/n)
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return tuple(round(v*100,2) for v in (p,mid-h,mid+h))

def overlap(a,b,n):
    if not 0<=min(a,b)<=max(a,b)<=n: raise ValueError
    return max(0,a+b-n),min(a,b)

def check(folder):
    for f,h in digests.items():
        if hashlib.sha256((folder/f).read_bytes()).hexdigest()!=h:
            raise ValueError(f)
    s1,s2,panda=tables(folder)
    matrix=[list(map(int,row[-4:])) for row in s2 if row[-5:-4]==['N']]
    assert len(matrix)==4
    for r in matrix: assert sum(r[:3])==r[3]
    assert [sum(c) for c in zip(*matrix[:3])]==matrix[3]
    a,b,c,t=matrix
    assert [a[3],b[3],c[3],t[3]]==[87,145,45,277]
    assert [int(r[1]) for r in s1 if len(r)==3 and r[1].isdigit()][-5:]==[7,14,104,88,64]
    assert t[:3]==[7+14,104,88+64]
    assert '54.6%' in ''.join(ET.parse(folder/'ect.xml').getroot().itertext())
    for name,row in zip(['improved','stable','worse','all'],matrix):
        print(name,'negative attribution',row[2],row[3],interval(row[2],row[3]))
    print('worse among negative',c[2],t[2],interval(c[2],t[2]))
    print('binary discordance',a[2]+b[2]+sum(c[:2]),t[3],interval(a[2]+b[2]+sum(c[:2]),t[3]))
    print('worse and clinically significant',interval(22,277))
    for week in ('2','6','12'):
        phq,beck,better=[r for r in panda if r[1:2]==[week]]
        for arm,i,n in [('sertraline',2,324),('placebo',4,329)]:
            x,y,z=[(int(r[i+1].split()[0]),int(r[i])) for r in (phq,beck,better)]
            assert all(0<=k<=m<=n for k,m in (x,y,z))
            print(week,arm,'PHQ Beck better',x,y,z,'PHQ yes + Beck no',overlap(x[0],y[1]-y[0],n),
                  'better + Beck no',overlap(z[0],y[1]-y[0],n))
if __name__=='__main__':
    check(Path(sys.argv[1]))
