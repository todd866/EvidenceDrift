import zipfile,xml.etree.ElementTree as ET
def get(path):
    with zipfile.ZipFile(path) as f:
        root=ET.fromstring(f.read('word/document.xml'))
    return [[''.join(c.itertext()).strip() for c in r.findall('{*}tc')] for r in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tr')]
from itertools import product
from hashlib import sha256
from pathlib import Path
import sys

pins={'4063697':'f5999e99655fb2badaa575bc64d780faeab0bdde58676786d72c1f4b04c3a42c',
      '16':'4fa8cf776f55bed89460fc74e6c443bca2c1f91b5c31aa46d23d1d3b1efc8aae',
      '24':'283560ffdb21ba157b20819d111e29d3561a39685c692c9304263e7566862e10',
      '4138988':'1d2f47736eba6766ca910c5144b6ad714fd398fa731c1968385996f0bfebb1b4'}

def project(leg,arm,both):
    # Standardised least-squares projection onto leg and arm.
    den=1-both**2
    bl=(leg-arm*both)/den
    ba=(arm-leg*both)/den
    r2=bl*leg+ba*arm
    assert den>0 and 0<=r2<=1
    return bl,ba,r2,r2-arm**2

def direction(x):
    refs={float(x[i])>0 for i in [7,9] if float(x[i+1].rstrip('*'))<.05}
    assert len(refs)==1
    return refs.pop()

def audit(rows,cut):
    sites=[]
    for j in (11,13,15,17):
        hits={x[0] for x in rows if float(x[j+1])<cut}
        discord=[(x[0],x[4],x[7],x[9],x[j],x[j+1]) for x in rows
                 if x[0] in hits and (float(x[j])==0 or (float(x[j])>0)!=direction(x))]
        sites.append((hits,discord))
    return sites

def run(root):
    for k,d in pins.items():
        assert sha256((root/k).read_bytes()).hexdigest()==d
    text=(root/'4063697').read_text()
    table=text.split('TRAIT2\tSAMPLE SIZE')[1].splitlines()[1:5]
    print('panel component leg arm arm_leg projection_leg projection_arm R2 gain_over_arm')
    for key,rows in [('main',[s.split('\t') for s in table]),('both_size',get(root/'16')[1:])]:
        assert [x[1] for x in rows]==['TBLH-BMD','LL-BMD','UL-BMD','UL-BMD']
        for j,label in [(3,'genetic'),(5,'residual')]:
            v=[float(x[j]) for x in rows[1:]]
            print(key,label,*v,*[round(a,7) for a in project(*v)])
            if j==3:
                ranges=[[a+b*float(x[4]) for b in (-1,0,1)] for x,a in zip(rows[1:],v)]
                grid=[project(*values) for values in product(*ranges)]
                print('one SE grid min and max R2 and max gain',round(min(z[2] for z in grid),6),
                      round(max(z[2] for z in grid),6),round(max(z[3] for z in grid),6))
                se=sum(float(rows[i][4]) for i in (1,3))
                print('arm_leg minus skull_leg, upper SE, conservative normal lower endpoint',
                      round(v[2]-v[0],5),round(se,5),round(v[2]-v[0]-1.96*se,6))
    for value in ('0.31','0.40','0.64'):
        assert 'rp\u200a=\u200a'+value in text
    print('main phenotypic',.31,.40,.64,*[round(a,7) for a in project(.31,.40,.64)])
    data=get(root/'24')[2:]
    assert len(set(x[0] for x in data))==66 and all(len(x)==19 for x in data)
    data=[x for x in data if x[11]!='n/a']
    assert len(data)==62
    for cut in (.05,.00019,.05/(4*66)):
        sites=audit(data,cut)
        print('threshold',cut,'order body excluding head, legs, arms, skull')
        print('hits',*[len(s) for s,d in sites])
        print('discordant',*[len(d) for s,d in sites])
        for _,d in sites:
            for x in d:
                print(*x)
        body,legs,arms,skull=[s for s,d in sites]
        print('union four, skull with any limb, skull with both, skull alone among four',
              len(body|legs|arms|skull),len(skull&(legs|arms)),len(skull&legs&arms),
              len(skull-(legs|arms|body)))
    ref=next(s.split('\t') for s in (root/'4138988').read_text().splitlines()
             if '\trs9533090a\t' in s)
    print('external allele and spine/neck signs',ref[6],ref[10],ref[13])

if __name__=='__main__':
    run(Path(sys.argv[1]))
