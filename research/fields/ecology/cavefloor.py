"""Read the three tables directly. Print grouped results only."""
import re
from statistics import median
from itertools import product
from sys import argv
import pymupdf

def read(path):
    with pymupdf.open(path) as doc:
        ages=' '.join(doc[3].get_text().split())
        for s in ['Shelly Brown Sand/ Upper Roof Spall Eastern 91 98','Lower Roof Spall Eastern 106 114',
                  'LB Sand 1 Western 91 94','DB Sand 2 Western 91 102','LB Sand 2 Western 91 102','DB Sand 3 Western 91 102']:
            assert s in ages
        t2,t3,t5=[' '.join(doc[p].get_text().split('Table '+str(t)+'\n')[-1].split())
                  for p,t in [(8,2),(12,3),(15,5)]]
    pattern=r'(.*?) (Rocky Shoreline|Sandy Beach/ Rocky Shore|None) (>10|\d+e\d+|\?) (\d+) (\d+) (\d+) (\d+) (0\.\d+|1\.\d+) (nd|\d+\.\d+)'
    matches=re.findall(pattern,t3.split('Avg magnetic susceptibility ')[1])
    assert len(matches)==19
    rows=[]
    for name,hab,dist,f,l,p,s,v,_ in matches:
        name=name.strip()
        where=t2.split('Primary core reduction ')[1].split(name,1)[1]
        area=re.search(r'(Western|Eastern|Northeastern) ',where)[1]
        if name not in t5:
            assert name in ['Truncation Fill','LB-Silt','Laminated Facies']
            continue
        label=re.search(re.escape(name+' '+hab)+r' (Moderate|Dense|Low) '+re.escape(dist),t5)[1]
        rows.append(dict(name=name,area=area,dist=dist,mixed=hab.startswith('Sandy'),
                         dense=label=='Dense',v=round(float(v)*1000),shell=int(s),lithic=int(l),fauna=int(f),pigment=int(p)))
    assert len(rows)==len(set(x['name'] for x in rows))==16
    return rows

def pooled(g,k):
    return sum(x[k]*x['v'] for x in g)/sum(x['v'] for x in g)

def bounds(g,k):
    # Half a last place in each volume and density. Ratios are monotone in
    # each input with others fixed, so corners enclose the possible means.
    means=[]
    for shifts in product((-.5,.5),repeat=len(g)):
        v=[x['v']+dv for x,dv in zip(g,shifts)]
        means.append(sum(x[k]*w for x,w in zip(g,v))/sum(v))
    return min(means)-.5,max(means)+.5

def run(rows):
    assert all(x['dense']==x['mixed']==(x['dist']=='1e2')==(x['area']=='Eastern') for x in rows)
    print('area distance n volume(L) median shell pooled shell lithic fauna pigment shell/lithic')
    groups={}
    for x in rows:
        groups.setdefault((x['area'],x['dist']),[]).append(x)
    for (a,d),g in groups.items():
        vals=[pooled(g,k) for k in ('shell','lithic','fauna','pigment')]
        print(a,d,len(g),sum(x['v'] for x in g),median(x['shell'] for x in g),
              *('%.3f'%v for v in vals+[vals[0]/vals[1]]))
    near=groups['Northeastern','0e1']
    mixed=groups['Eastern','1e2']
    recent=[x for x in mixed if x['name']!='Lower Roof Spall']
    west=groups['Western','2e3']
    assert len(recent)==2
    for k in ('shell','lithic','fauna','pigment'):
        print('overlapping ages east west ratio, E>W pairs',k,'%.3f %.3f %.3f'%(
            pooled(recent,k),pooled(west,k),pooled(recent,k)/pooled(west,k)),
            sum(x[k]>y[k] for x in recent for y in west))
    print('overlapping ages shell per lithic east/west %.3f'%(
        pooled(recent,'shell')*pooled(west,'lithic')/(pooled(west,'shell')*pooled(recent,'lithic'))))
    for g in (near,mixed):
        print('shell rounding bounds %.3f %.3f'%bounds(g,'shell'))
    print('all 0-1 pooled shell %.3f'%pooled(near+groups['Western','0e1'],'shell'))
    print('omit one eastern unit, then one northeastern near unit, east minus near')
    for g in [mixed,near]:
        print(*('%.2f'%(pooled([x for x in mixed if x!=z],'shell')-
                         pooled([x for x in near if x!=z],'shell')) for z in g))
    for a,d,e in [('Western','2e3','>10'),('Northeastern','0e1','5e6')]:
        u,v=groups[a,d],groups[a,e]
        print(a,'nearer/farther shell, lithic, fauna, shell/lithic',
              *('%.3f'%t for t in [pooled(u,k)/pooled(v,k) for k in ['shell','lithic','fauna']]+
                 [pooled(u,'shell')*pooled(v,'lithic')/(pooled(u,'lithic')*pooled(v,'shell'))]))
    for g in (near,mixed,near+groups['Western','0e1']):
        print('shell numerator, volume',sum(x['shell']*x['v'] for x in g),sum(x['v'] for x in g))
if __name__=='__main__':
    run(read(argv[1]))
