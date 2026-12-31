"""Local citation graph and numerical audit of a citing study."""
from math import sqrt
import re
from pathlib import Path
import json
import sys
from hashlib import sha256
from collections import Counter
from xml.etree import ElementTree as ET

SEEDS={'27043772':('10.1097/mej.0000000000000397','criteria-directed protocol'),
       '31039800':('10.1186/s13049-019-0619-1','traumalert')}
HASHES={'PMC13419021':'71f492e6093d7cbdc4352a6c413c735452e19dfbeb9557930d27800b05c77cea',
        'PMC11734763':'3437acb8c8cbd4ee7b155bc22b53fbbcdc8864fa826e4a444615a3dac958d72d',
        'PMC9008338':'483f2101e399d66364ee95e45003f2ca5f84e01d8701c689045cf1803abb24c3',
        'PMC8917734':'cbd224b870f4aa55f7309bd46dc25fa913b0bbe1afaa53bcff14e95cf379bb37'}


def clean(x):
    return ' '.join(''.join(x.itertext()).split())


def graph(folder):
    meta=json.loads((folder/'metadata.json').read_text())['resultList']['result']
    by={(r['source'],r['id']):r for r in meta}
    edges=[]
    for seed,terms in SEEDS.items():
        src=json.loads((folder/(seed+'.json')).read_text())
        keys={(r['source'],r['id']) for r in src['citationList']['citation']}
        if len(keys)!=src['hitCount']:
            raise ValueError('incomplete citations')
        for key in sorted(keys):
            rec=by.get(key)
            if not rec or rec['isOpenAccess']!='Y':
                edges.append((seed,*key,'','unread'))
                continue
            k=rec['pmcid']
            path=folder/(k+'.1.xml')
            if k in HASHES and sha256(path.read_bytes()).hexdigest()!=HASHES[k]:
                raise ValueError(k)
            d=ET.parse(path)
            if key[1] not in [clean(a) for a in d.findall('.//article-id')]:
                raise ValueError('wrong document')
            refs={a.get('id') for a in d.findall('.//ref') if any(
                s in clean(a).lower() for s in (seed,*terms))}
            if len(refs)!=1 or None in refs:
                raise ValueError('ambiguous reference')
            count=sum(bool(refs.intersection(x.get('rid','').split()))
                      for x in d.find('body').iter('xref'))
            edges.append((seed,*key,k,str(count)))
    return edges



def ci(a,n,method):
 if not 0<=a<=n or not n or method not in ('wilson','wald'):
  raise ValueError('invalid interval request')
 p=a/n;z=1.959963984540054
 if method=='wilson':
  m=(p+z*z/(2*n))/(1+z*z/n)
  d=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 else:m=p;d=z*sqrt(p*(1-p)/n)
 return (max(0,m-d)*100,min(1,m+d)*100)
def parse(d):
 for i,t in enumerate(d.findall('.//table-wrap'),1):
  for tr in t.findall('.//tr')[1:]:
   r=[clean(c) for c in tr]
   if not r[1]:continue
   if i==1:a,n=map(int,r[1].split('/'))
   else:a,n=int(r[2]),int(r[1])
   key=r[0].split()[0]
   shown=tuple(map(float,re.findall(r'\d+(?:\.\d+)?',r[-1])))
   yield i,key,a,n,shown
def fits(shown,c):
 return len(shown)==2 and all(abs(x-y)<=.0500001 for x,y in zip(shown,c))


def check(folder):
    import csv
    edges=graph(folder)
    with Path(__file__).with_name('nordic.csv').open() as f:
        if list(csv.reader(f))[1:]!=[list(x) for x in edges]:
            raise ValueError('citation graph changed')
    print('edges',len(edges),'unique',len({e[1:3] for e in edges}),Counter(e[4] for e in edges))
    d=ET.parse(folder/'PMC13419021.1.xml')
    for s in ['Wilson','highest-priority criterion','248','255','0.2%','77.4%']:
        if s not in clean(d.getroot()):
            raise ValueError(s)
    for k,terms in {
        'PMC11734763':['reduces over- and under-triage','success of these protocols in Sweden'],
        'PMC9008338':['golden time','trauma criteria'],
        'PMC8917734':['without compromising the undertriage','7.1 to 11.2%']
    }.items():
        text=clean(ET.parse(folder/(k+'.1.xml')).find('body'))
        if not all(t in text for t in terms):
            raise ValueError(k)
    data=list(parse(d))
    counts=Counter()
    for i,key,a,n,shown in data:
        w=ci(a,n,'wilson')
        counts[i,'total']+=1
        counts[i,'missing']+=int(not shown)
        for method in ('wilson','wald'):
            counts[i,method]+=int(fits(shown,ci(a,n,method)))
        if i==3 and key.startswith('3.'):
            print(key,a,n,shown,tuple(round(v,2) for v in w))
    if [(a,n) for i,k,a,n,s in data if i==3 and k.startswith('3.')]!=[
            (1,68),(0,68),(0,9),(0,1),(1,111),(7,76)]:
        raise ValueError('mechanism')
    print(counts)
    if [(counts[i,'total'],counts[i,'missing'],counts[i,'wilson'],counts[i,'wald'])
            for i in (1,2,3)]!=[(8,0,8,4),(5,0,5,0),(29,8,0,18)]:
        raise ValueError('interval reconstruction')


if __name__=='__main__':
    check(Path(sys.argv[1])/'sweden-citing')
