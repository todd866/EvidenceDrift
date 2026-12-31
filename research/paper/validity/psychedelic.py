"""Check all 16 printed longitudinal contrasts, conditional on a Wald interpretation."""
import math,hashlib,sys,re
from xml.etree import ElementTree as ET
from pathlib import Path

def extract(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='835587ed971253f97df8fbb7ee30062c7aa0bad20cba3f240cc597d54d6d0850':
        raise ValueError('source changed')
    root=ET.fromstring(raw)
    table=list(root.iter('table-wrap'))[2]
    rows=[[' '.join(''.join(c.itertext()).split()) for c in r] for r in table.iter('tr')]
    assert rows[18][0].startswith('1B)')
    for row in rows[2:18]:
        if len(row)==5:
            name=row[0].split('(')[-1].rstrip(')')
        time,bs,ci,_=row[-4:]
        def nums(s):return [float(x) for x in re.findall(r'-?\d+\.?\d*',s.replace('−','-'))]
        b,s=nums(bs)
        l,u=nums(ci)
        yield name,time,b,s,l,u

def normal(b,s):
    if s<=0: raise ValueError
    return math.erfc(abs(b)/s/math.sqrt(2))

def run(path):
    rows=list(extract(path))
    assert len(rows)==16
    for name,time,b,s,l,u in rows:
        print(name,time,b,s,l,u,'approx two-sided normal p',round(normal(b,s),6))
    x=next(r for r in rows if r[:2]==('WSAS','Month 6'))
    b,s=map(abs,x[2:4])
    print('WSAS month 6 normal p range from rounding',round(normal(b+.005,s-.005),9),round(normal(b-.005,s+.005),9))
    print('follow-up completion',25/30,21/29,'fraction lost',13/59)

if __name__=='__main__':run(Path(sys.argv[1]))
