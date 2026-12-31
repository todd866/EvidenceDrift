"""BE-ACTIV endpoint sensitivity reconstruction from OSF gtezd. Requires numpy and pdftotext."""
import sys,hashlib,subprocess
from pathlib import Path
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()=='42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba'
text=subprocess.check_output(['pdftotext','-layout',sys.argv[1],'-'],text=True)
import re,collections
rows=[]
lines=text.split('D. Characteristics of included studies')[-1].split('E. Classification of interventions')[0].splitlines()
for i,line in enumerate(lines):
 m=re.search(r"Response imputed|Response at 1-year|author.s?['’]? definition",line)
 if not m: continue
 z=re.split(r'\s+([BC])\s+',line,maxsplit=1)
 assert len(z)==3
 name,t,rest=z
 code=rest.split()[0]
 if '->' not in code: code+=lines[i+1].strip().split()[0]
 n=re.search(r'\s(?:DSM\S*|ICD\S*|RDC|Feighn)\s+(\d+(?:\.\d+)?)\s',rest)[1]
 k=line[:m.start()].split()[-1]
 rows.append((name.strip(),code,n,k))

assert len(rows)==211 and len(set(r[0] for r in rows))==81

import numpy as np
labels=sorted({c for a,c,n,k in rows}-{'TAU->nat'})+['TAU->nat']
assert len(labels)==34
def fit(tau,events=(19,6),omit=False,icc=0):
    groups=collections.defaultdict(lambda:collections.defaultdict(lambda:np.zeros(2)))
    for a,c,n,k in rows:
        if a=='Meeks2015':
            if omit:continue
            k=events[int(c=='TAU->nat')]
        groups[a][c]+=np.array([float(k),float(n)-float(k)])
    M=np.zeros((34,34))
    b=np.zeros(34)
    for a,d in groups.items():
        if len(d)<2:continue
        x=np.array(list(d.values()))
        if not x.all():x+=.5
        y=np.log(x[:,0]/x[:,1])
        de=1+(82/23-1)*icc if a=='Meeks2015' else 1
        w=1/((1/x).sum(axis=1)*de+tau/2)
        W=np.diag(w)-np.outer(w,w)/sum(w)
        i=[labels.index(s) for s in d]
        M[np.ix_(i,i)]+=W
        b[i]+=W@y
    V=np.linalg.inv(M[:-1,:-1])
    center=V@b[:-1]
    width=1.96*np.sqrt(V.diagonal())
    return dict(zip(labels,np.exp(np.array([center,center-width,center+width]).T)))
ba='BA+TAU->nat'

section=text.split('J.7   NMA distinguishing')[-1].split('Sustained response')[0]
targets={k.replace('Family+AD->Familty+AD','Family+AD-'):np.array([o,l,h],float)
         for k,o,l,h in re.findall(r'(\S+->\S+)\s+([\d.]+) \[([\d.]+);\s+([\d.]+)\]',section)}
assert len(targets)==33 and set(targets)==set(labels[:-1])
assert np.allclose(targets[ba],[2.24,1.12,4.49])
model=fit(.196)
errors={k:abs(model[k][0]/v[0]-1) for k,v in targets.items() if k!=ba}
print('other ORs median and max relative error',np.median(list(errors.values())),max(errors.values()))
print('BA baseline, illustrative, excluded',model[ba],fit(.196,(12,8))[ba],fit(.196,omit=True)[ba])
for t in [0,.1,.196,.3,.4]:
    checks=np.array([fit(t,(a,b),icc=r)[ba] for a in (11,12,13) for b in (7,8,9) for r in (0,.05,.1,.2)])
    print(t,checks.min(axis=0),checks.max(axis=0),sum(checks[:,1]>1))

    assert len(checks)==36 and np.all(checks[:,1]<1)
# Separate direct-only check. Use printed randomized sizes throughout.
def direct(events):
    data=[]
    for a,c,n,k in rows:
        if c!=ba:continue
        for other,code,m,j in rows:
            if other!=a or code!='TAU->nat':continue
            x,y=events if a=='Meeks2015' else (int(k),int(j))
            z=np.array([x,int(n)-x,y,int(m)-y])
            data.append((np.log(z[0]*z[3]/(z[1]*z[2])),1/(.196+sum(1/z))))
    assert len(data)==3
    vals,w=np.array(data).T
    return np.exp(np.average(vals,weights=w)+np.array([0,-1.96,1.96])/np.sqrt(sum(w)))
print('direct',direct((19,6)),direct((12,8)))
