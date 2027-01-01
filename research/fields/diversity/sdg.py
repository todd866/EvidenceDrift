"""SDG2 cross-trench chronology. Each comparison dates samples, never a tool."""
from pathlib import Path
import re, sys, zipfile
import xml.etree.ElementTree as ET
from hashlib import sha256
import numpy as np
from negev import curve, calibrate, compare, BONE

def load(d):
    for name,digest in [
        ('PMC7252617.1.txt','c2744e88636f50664dda83e8e827be75bfe9b8bdf82c35972aec6a371ea9cd61'),
        ('pone.0232682.s005.txt','081ca3935ab97accd18094086f89552873497637cf9a9ad35d4163beab3e30fa'),
        ('s2','6a16b489d5443372f2c1c3bad1e875b9b164ce81fcea3dca5e892592fe2fbbb3'),
        ('intcal13','0af281d2b559143ea9230c45e3c709137d868b8dbc09abf1ad16739fdb424cbd')]:
        assert sha256((d/name).read_bytes()).hexdigest()==digest
    data={}
    for line in (d/'PMC7252617.1.txt').read_text().splitlines():
        r=line.split('\t')
        if len(r)>8 and r[3].startswith('OZ'):
            data[r[3]]=(r[0],int(r[7].replace(',','')),int(r[8]))
    model=re.findall(r'R_Date\("(OZ\w+)", (\d+), (\d+)\)',(d/'pone.0232682.s005.txt').read_text())
    assert len(model)==len(data)==18
    assert {k:(int(a),int(b)) for k,a,b in model}=={k:v[1:] for k,v in data.items()}
    with zipfile.ZipFile(d/'s2') as z:
        rows=ET.fromstring(z.read('word/document.xml')).findall('.//{*}tr')
    table={}
    for r in rows:
        cells=[''.join(i.itertext()) for i in r.findall('{*}tc')]
        table[cells[0]]=cells
    return data,table

def within(x,y,w):
    # For each possible age i, sum mass from i-w through i+w inclusive.
    i=np.arange(len(y))
    f=np.r_[0.,y.cumsum()]
    return np.sum(x*(f[np.minimum(i+w+1,len(y))]-f[np.maximum(i-w,0)]))

def ordered(old,middle,young):
    weights=old[::-1].cumsum()[::-1]*middle*young.cumsum()
    return weights.sum(),weights/weights.sum()

def report(d):
    data,table=load(d)
    print("18 Table 1 inputs match S3 Appendix model")
    for key in ['OZV660','OZV658','OZV653','OZW267','OZV659','OZV661','OZV655','OZW026']:
        r=table['R_Date '+key]
        print(key,*data[key],*r[4:7],*r[10:13])
    for key in ['Boundary 8/7','Boundary 7/6','Boundary Start 5']:
        print(key,*table[key][-4:-1])
    t,m,s=np.loadtxt(d/'intcal13',delimiter=',',encoding='latin1',usecols=(0,1,2))[::-1].T
    c13=tuple(np.interp(np.arange(50001),t,v) for v in [m,s])
    for name,c in [('IntCal13',c13),('IntCal20',curve(d.parent/'intcal20'))]:
        y=calibrate(c,*BONE['Tianyuan'][:2])
        ages={k:calibrate(c,a,b) for k,(layer,a,b) in data.items()
              if layer in ('Gravel','CL7','CL6','CL5')}
        g,h,j=[ages[k] for k in ('OZV660','OZV658','OZV653')]
        p,cond=ordered(g,h,j)
        print(name,'percent gravel >= CL7 >= CL6',round(100*p,4))
        print("sample / median BP / % older than Tianyuan / % within 500,1000,2000 years")
        for k,x in [('Tianyuan',y),*ages.items(),('CL7_ordered',cond)]:
            print(k,np.searchsorted(x.cumsum(),.5),
                  '-' if k=='Tianyuan' else round(compare(x,y,1)[0]*100,4),
                  *([] if k=='Tianyuan' else [round(100*within(x,y,w),4) for w in [500,1000,2000]]))
        # Give each sample an independent chance of a displacement by up to
        # 5000 calendar years either way. Reflect no tails into the age grid.
        for e in [.01,.05,.2]:
            moved=[]
            for x in [g,h,j]:
                f=np.r_[0.,x.cumsum()]
                i=np.arange(len(x))
                alt=(f[np.minimum(i+5001,len(x))]-f[np.maximum(i-5000,0)])/10001
                moved.append((1-e)*x+e*alt/alt.sum())
            mass,posterior=ordered(*moved)
            stable=((1-e)*h*moved[0][::-1].cumsum()[::-1]*moved[2].cumsum()).sum()/mass
            print("offset prior / % order, CL7 offset given order, within 1k given order",
                  e,round(100*mass,3),round(100*(1-stable),3),round(100*within(posterior,y,1000),3))

if __name__=='__main__':
    report(Path(sys.argv[1]))
