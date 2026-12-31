"""Single-study comparison sensitivity reconstruction from OSF gtezd. Requires numpy and pdftotext."""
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
section=text.split('J.7   NMA distinguishing')[-1].split('Sustained response')[0]
targets={k.replace('Family+AD->Familty+AD','Family+AD-'):np.array([o,l,h],float)
         for k,o,l,h in re.findall(r'(\S+->\S+)\s+([\d.]+) \[([\d.]+);\s+([\d.]+)\]',section)}
assert len(targets)==33 and set(targets)==set(labels[:-1])
leaves={}

for sym in targets:
 ar=[a for a,c,n,k in rows if c==sym]
 if len(set(ar))!=1:continue
 sel=[r for r in rows if r[0]==ar[0]]
 if set(x[1] for x in sel)!={sym,'TAU->nat'}:continue
 ns=[(sum(float(n) for a,c,n,k in sel if c==cc),sum(int(k) for a,c,n,k in sel if c==cc)) for cc in [sym,'TAU->nat']]
 (n,a),(m,b)=ns
 o,l,h=targets[sym];v=sum(1/j for j in (a,n-a,b,m-b))
 leaves[sym]=(a,n,b,m)
 print(sym,ns,a*(m-b)/(n-a)/b,o,(np.log(h/l)/3.92)**2-v)

import json
assert len(leaves)==3
reg=json.loads(Path(sys.argv[2]).read_text())
assert reg['protocolSection']['identificationModule']['nctId']=='NCT01114334'
out=reg['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][0]
assert out['title']=='Depression Remission' and out['timeFrame']=='36 weeks'
groups={g['id']:g['title'] for g in out['groups']}
def read(items):
    return {groups[x['groupId']]:int(x['value']) for x in items}
den=read(out['denoms'][0]['counts'])
num=read(out['classes'][0]['categories'][0]['measurements'])
observed=tuple(x for title in ['Motivational Interview With GBMM','Guideline-based Medical Management']
               for x in (num[title],den[title]))
assert observed==(15,67,4,58)
review=leaves['MI+TAU->nat']
assert review==(round(.2176*88),88,round(.0725*80),80)
print("OR from printed imputed risks",.2176*.9275/(.7824*.0725))
for a,n,b,m in [observed,(15,88,4,80),review]:
    o=a*(m-b)/(b*(n-a))
    v=sum(1/x for x in [a,n-a,b,m-b])
    print((a,n,b,m),o,"threshold for lower limit=1",(np.log(o)/1.96)**2-v)
    for tau2 in [0,.176,.196]:
        w=np.exp(1.96*np.sqrt(v+tau2))
        print(tau2,o/w,o*w)
