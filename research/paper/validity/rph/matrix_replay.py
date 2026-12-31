"""Two different denominators for undertriage. Integer subset audit."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
import sys

# Severe full, nonsevere full, severe without full, nonsevere without full.
K=((230,864,17,297),(225,631,24,586))
T=((43,107,50,987),(40,104,39,512))
LIMITED=(988,531)
RETAINED=(707,316)
RATES=((675,59,537),(682,76,676))


def check(folder):
    for pmc,digest,anchors in [
        ('PMC5753828','3b548a423df004f638685a0f62ff76988554971e210be20bb8aa1beb20707906',
         ['230/247','297/1161','225/249','586/1217','1−sensitivity','1−specificity']),
        ('PMC6492485','a85e9146b172b1182d8191958c5d06a8621f12e814faeeea820283d3ac2e78d5',
         ['107/150','104/144','50/1037','39/551','50/93','39/79','988 limited','531 limited',
          '1311 patients','707 to 316','67.5%','68.2%','5.9%','7.6%','53.7%','67.6%'])]:
        path=sorted(folder.glob(pmc+'.*xml'))[-1]
        if sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError(pmc)
        s=' '.join(''.join(ET.parse(path).find('.//body').itertext()).split())
        for a in anchors:
            if a not in s:
                raise ValueError((pmc,a))


def rates(row,prev):
    t,x,f,y=row
    miss=F(f,t+f)
    spec=F(y,x+y)
    return miss,F(f,f+y),prev*miss/(prev*miss+(1-prev)*spec),F(x,t+x),1-spec


def hit(a,b,target):
    return b>0 and (2*target-1)*b<=2000*a<=(2*target+1)*b


def candidates(i,drop):
    tp,fp,fn,tn=T[i]
    over,matrix,miss=RATES[i]
    # Full teams and severe cases have positive denominators. Zero cells allowed.
    for f in range(fn+1):
        for t in range(tp+1):
            if not t+f or ((i,'miss') not in drop and not hit(f,t+f,miss)):
                continue
            for x in range(fp+1):
                if not t+x or ((i,'over') not in drop and not hit(x,x+t,over)):
                    continue
                for d in range(RETAINED[i],RETAINED[i]+fn+tn-LIMITED[i]+1):
                    if 0<=d-f<=tn and ((i,'matrix') in drop or hit(f,d,matrix)):
                        yield t,x,f,d-f


def pairs(*drop):
    old=list(candidates(0,drop))
    return [(a,b) for b in candidates(1,drop) for a in old if sum(a+b)==1311]


def report():
    for name,study in [('Karolinska',K),('TRAUMALERT',T)]:
        p=F(study[0][0]+study[0][2],sum(study[0]))
        for row in study:
            print(name,*(round(float(v*100),4) for v in rates(row,p)))
    for drop in [(),((1,'miss'),),((1,'over'),),((0,'miss'),(1,'miss'))]:
        group=pairs(*drop)
        print('omitted',drop,'pairs',len(group))
        for i in (0,1):
            if group:
                r=[rates(g[i],F(1,2))[0] for g in group]
                print('miss range',min(r),max(r))


if __name__=='__main__':
    check(Path(sys.argv[1]))
    report()
