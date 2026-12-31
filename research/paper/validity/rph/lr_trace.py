"""Check endpoint identity through Table 2 of PMID 29108469 and review Table 4."""
import hashlib
import math
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET
from cap_screen import text

# Manual transcription, source PDF p. 755. Group size, ICH, neurosurgery or death.
N=1147
COUNTS={'Any anticoagulant':(434,47,6),'DOAC':(41,3,0),'Aspirin only':(204,25,1),
        'Other antiplatelet only':(49,4,2),'Warfarin only':(88,8,2)}
TOTAL={'ICH':112,'Composite b':22}


def ratios(n,a,e):
    if not (0<e<N and 0<=a<=min(n,e) and 0<=n-a<=N-e):
        raise ValueError('impossible cells')
    def lr(x,y):
        if y==0:
            raise ValueError('undefined ratio')
        if x==0:
            return (0.,)
        est=(x/e)/(y/(N-e))
        width=1.96*math.sqrt(1/x-1/e+1/y-1/(N-e))
        return est,est*math.exp(-width),est*math.exp(width)
    return lr(a,n-a),lr(e-a,N-e-(n-a))


def reported(folder):
    def get(name,sha):
        f=folder/name
        if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:
            raise ValueError(name)
        return ET.parse(f)
    guide=get('PMC9323557.xml','406b2d968a1a71d4c0d2c942c26e54586fb1b83556ae20ecea808a15658fa530')
    rev=get('PMC9545392.xml','bd4b4955369e9ec053b2bedab57e2ee5583da886eb213c759f89f23288d069bc')
    p=next(p for p in guide.findall('.//body//p') if 'anticoagulant use for triage' in text(p))
    refs={r.get('id'):text(r) for r in guide.findall('.//ref')}
    targets=' '.join(refs.get(x.get('rid'),'') for x in p.iter('xref'))
    for anchor in ('10.1111/acem.14489','10.1089/neu.2017.5232'):
        if anchor not in targets:
            raise ValueError(anchor)
    if 'EMS Judgment' not in text(p) or '0.73–1.8' not in text(p):
        raise ValueError('guideline anchor')
    if not any(text(r).startswith('43 ') and '29108469' in text(r) for r in rev.findall('.//ref')):
        raise ValueError('source link')
    result={}
    for row in rev.findall('.//table-wrap')[3].findall('.//tr'):
        if '2018' in text(row[0]) and '43' in text(row[0]):
            name,end=[text(c) for c in row[1:3]]
            pair=tuple(tuple(map(float,re.findall(r'\d+(?:\.\d+)?',text(c)))) for c in row[3:5])
            if (name,end) in result:
                raise ValueError('duplicate row')
            result[name,end]=pair
    if set(result)!={(k,e) for k in COUNTS for e in TOTAL}:
        raise ValueError('missing row')
    return result


def matching(data,e):
    return all(all(abs(x[0]-y[0])<.005000001 for x,y in zip(ratios(n,a,e),
                  data[name,'Composite b'],strict=True))
               for name,(n,_,a) in COUNTS.items() if name!='Any anticoagulant')


def replay(folder):
    data=reported(folder)
    for (name,end),pair in data.items():
        n,ich,comp=COUNTS[name]
        a=ich if end=='ICH' else comp
        for e in sorted({TOTAL[end],112}):
            est=ratios(n,a,e)
            bad=[(i,j,x,round(y,4)) for i,(u,v) in enumerate(zip(pair,est,strict=True))
                 for j,(x,y) in enumerate(zip(u,v,strict=True)) if abs(x-y)>.005000001]
            print(name,end,e,[round(x[0],3) for x in est],bad)
    print('compatible event totals',[e for e in range(2,N-203+1) if matching(data,e)])


if __name__=='__main__':
    replay(Path(sys.argv[1]))
