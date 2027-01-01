"""Recompute Blasco et al. Table S2 from a local verified copy of the supplement."""
from pathlib import Path
import hashlib
import re
import sys
import numpy as np
from pypdf import PdfReader


def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='1f3035bf6a4c0ae5020c05c31e215c065b7e530783938bd4f146d6eef67c1dc1'
    page=PdfReader(path).pages[6].extract_text()
    rows=[]
    for line in page.splitlines():
        m=re.search(r'(\d+) SC(\d) (\S+) (.*)$',line)
        if not m:
            continue
        week,scenario,ref,data=m.groups()
        bone,_,_,marrow,pct,kcal,_=data.split()
        rows.append([int(week),int(scenario),float(bone),float(marrow),float(pct[:-1]),float(kcal),'(2)' in ref])
    x=np.array(rows)
    t,s,b,w,y,e,skinless=x.T
    assert len(x)==45 and np.allclose(e,9.4*w)
    assert np.max(abs(100*w/b-y)) < .051
    print('Table S2 n, range kcal, implied factor',len(x),e.min(),e.max(),9.4)
    print('autumn w2 mean kcal',round(e[(s==1)&(t==2)].mean(),2))
    print('spring w6 mean kcal',round(e[(s==2)&(t==6)].mean(),2))
    print('counts and kcal range weeks 5+')
    for j in [1,2]:
        z=e[(s==j)&(t>=5)]
        print(j,len(z),z.min(),z.max())
    for j in [1,2,3]:
        use=s==j
        v=t[use]
        target=(100*w/b)[use]
        fit=np.polyfit(v,target,1)
        rmse=np.sqrt(np.sum((target-np.polyval(fit,v))**2)/(len(v)-2))
        print("separate scenario slope intercept residual SD",j,*np.round([*fit,rmse],5))
    design=np.column_stack([np.ones(len(t))]+[t*(s==j) for j in [1,2,3]])
    for label,mask in [('all',t>=0),('skin retained',skinless==0),('through week 4',t<=4)]:
        a=design[mask]
        target=(100*w/b)[mask]
        beta=np.linalg.lstsq(a,target,rcond=None)[0]
        se=np.sqrt(np.diag(np.linalg.inv(a.T@a))*np.sum((target-a@beta)**2)/(len(a)-4))
        print(label,len(a),'intercept autumn spring indoor',np.round(beta,4),'OLS SE',np.round(se,4))


if __name__=='__main__':
    check(Path(sys.argv[1]))
