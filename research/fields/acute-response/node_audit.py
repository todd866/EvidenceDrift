"""Sensitivity reconstruction from OSF gtezd. Requires numpy and pdftotext."""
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
from itertools import combinations
def node(c):
 if c in ['NT->nat','pl->nat']:return None
 if c=='AD->pl':return None
 if c=='Family+AD-': return 'COM->COM'
 a,b=c.split('->')
 if a=='TAU':return 'STD'
 if a=='pl':return 'pill placebo'
 if a=='AD':return 'PHA->'+{'AD':'PHA','nat':'nat','CBT+AD':'COM'}[b]
 t='COM' if '+' in a else 'PSY'
 return t+'->'+('nat' if b=='nat' else t)
g=collections.defaultdict(set)
for a,c,n,k in rows:
 if node(c):g[a].add(node(c))
edges=collections.Counter(tuple(sorted(pair)) for ns in g.values() for pair in combinations(ns,2))
txt=text.split('G.2.2 Local test of inconsistency')[-1].split('Legend:')[0]
reported={tuple(sorted(p.replace('_',' ').split(':'))):int(k) for p,k in re.findall(r'([\w:>\-]+)\s+(\d+)\s+\d',txt.replace('pill placebo','pill_placebo')) if ':' in p}
print(len(reported),sum(reported.values()),sum(edges.values()))
for pair,k in reported.items():
 if k!=edges[pair]:print(pair,k,edges[pair])
print(collections.Counter(node(c) for a,c,n,k in rows))

import numpy as np
C='COM->nat'
P='PSY->nat'
S='STD'
def pool(change=(),omit=(),tau=.196):
 studies=collections.defaultdict(lambda:collections.defaultdict(lambda:np.zeros(2)))
 for ix,(a,c,n,k) in enumerate(rows):
  if a in omit:continue
  v=P if ix in change else node(c)
  if v:studies[a][v]+=np.array([float(k),float(n)-float(k)])
 labels=sorted(set().union(*(d.keys() for d in studies.values()))-{S})
 idx={s:i for i,s in enumerate(labels+[S])}
 M=np.zeros((9,9));b=np.zeros(9)

 for a,d in studies.items():
  if len(d)<2:continue
  x=np.array(list(d.values()))
  if not x.all():x+=.5
  y=np.log(x[:,0]/x[:,1])
  w=1/((1/x).sum(axis=1)+tau/2)
  W=np.diag(w)-np.outer(w,w)/sum(w)
  i=[idx[s] for s in d]
  M[np.ix_(i,i)]+=W;b[i]+=W@y

 fit=np.linalg.solve(M[:-1,:-1],b[:-1])
 d=np.eye(8)[idx[C]]-np.eye(8)[idx[P]]
 se=np.sqrt(d@np.linalg.solve(M[:-1,:-1],d))
 return np.exp([d@fit,fit[idx[C]],fit[idx[P]],d@fit-1.96*se,d@fit+1.96*se])

def matches(pair):
 groups=collections.defaultdict(set)
 for i,(a,c,n,k) in enumerate(rows):
  v=P if i in pair else node(c)
  if v:groups[a].add(v)
 counts=collections.Counter(tuple(sorted(e)) for ns in groups.values() for e in combinations(ns,2))
 return all(counts[e]==k for e,k in reported.items()) and sum(counts.values())==sum(reported.values())

assert len(reported)==36
eligible=[i for i,r in enumerate(rows) if r[1].endswith('+TAU->nat')]
assert len(eligible)>2
choices=[p for p in combinations(eligible,2) if matches(p)]
sup=[a for a,c,n,k in rows if c=='SUP->nat']
assert [len(g[a]) for a in sup]==[2,1,1]
print('eligible, pairs, matching',len(eligible),len(list(combinations(eligible,2))),len(choices))
print('base',pool(),'without CM',pool(omit=sup[:1]))
print('collapsed studies',sum(len(ns)<2 for ns in g.values()),len(g))
assert len(choices)==384 and len(eligible)==57
for t in [0,.196,.4]:
 x=np.array([pool(p,tau=t) for p in choices])
 y=np.array([pool(p,sup[:1],t) for p in choices])
 print(t,'all',x.min(axis=0),x.max(axis=0),'omit',y.min(axis=0),y.max(axis=0))
 print('paired ratio', (y/x).min(axis=0),(y/x).max(axis=0))
 assert np.allclose(pool(omit=sup[1:],tau=t),pool(tau=t))
 print('below 1, switch up, intervals excluding one',sum(x[:,0]<1),sum((x[:,0]<1)&(y[:,0]>1)),sum((x[:,3]>1)|(x[:,4]<1)))
 close=np.abs(x[:,0]-1.08)<.005
 if close.any():print('near 1.08',sum(close),y[close,0].min(),y[close,0].max())
 print('all three point estimates match',sum((np.abs(x[:,:3]-[1.08,1.97,1.83])<.005).all(axis=1)))
 print('all five match',sum((np.abs(x-[1.08,1.97,1.83,.74,1.56])<.005).all(axis=1)))
