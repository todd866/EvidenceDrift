"""Extract season labels and bound winter trip fractions at Haua Fteah."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import re
import sys
import matplotlib.pyplot as plt
import numpy as np
import pymupdf

SEASONS=['Winter','Spring','Summer','Autumn']
KEYS=['MT-10/SPIT 11','MT-10/SPIT 78','MT-11/SPIT 10','UT-1/135 CPP','UT-2/SPIT 7',
      'UT-2/SPIT 6–8','UT-2/SPIT 8–9','UT-2/SPIT 9']+[f'UT-2/{j} CPP' for j in range(130,134)]


def extract(root):
    tree=json.loads((root/'haua-tree.json').read_text())
    assert not tree['truncated'] and tree['sha']=='40f0ba4d5d710b391c5afc0a4aaa282a9a337784'
    folders=Counter(d['path'].rsplit('/',1)[0] for d in tree['tree']
                    if d['type']=='tree' and d['path'].count('/')==2)
    with pymupdf.open(root/'haua0.pdf') as doc:
        table=doc[8].get_text().split('Winter\nSpring\nSummer\nAutumn\n')[1]
        rows=[]
        for block,n in zip(table.split('Total Capsian')[0:1]+[table.split('UT-2 VII')[1].split('Total Neolithic')[0]],[4,8]):
            vals=[int(v.replace('–','0')) for v in map(str.strip,block.splitlines())
                  if re.fullmatch(r'–|[0-9]{1,2}',v) and v!='78']
            assert len(vals)==4*n
            rows.extend(np.array(vals).reshape(n,4).tolist())
    with pymupdf.open(root/'haua1.pdf') as doc:
        raw=' '.join((doc[24].get_text()+doc[25].get_text()).split())
    top=[]
    for block in (raw.split('Neolithic ')[1].split('Capsian ')[0],raw.split('Capsian ')[1].split('Oranian ')[0],raw.split('Oranian ')[1]):
        data=re.findall(r'(\w+) (\S+) (\S+) (\S+) (Lower|Upper|Intermediate) (\w+) (\w+) (Winter|Spring|Summer|Autumn)',block)
        top.append(data)
    assert list(map(len,top))==[16,14,16]
    return folders,rows,top


def classify(entry,low,high):
    v=float(entry[3].replace('−','-').replace('∗',''))
    if v>high:
        return 'Winter'
    if v<low:
        return 'Summer'
    return {'Cooling':'Autumn','Warming':'Spring'}.get(entry[6],'Unknown')


def bounds(rows,k):
    total=np.sum(rows,axis=0).tolist()
    few=np.sum((np.array(rows)+k-1)//k,axis=0).tolist()
    return Fraction(few[0],few[0]+sum(total[1:])),Fraction(total[0],total[0]+sum(few[1:]))


def first_overlap(top,limpet):
    return next(k for k in range(1,100) if bounds([top],k)[0]<=bounds(limpet,k)[1])


def main(root,chart):
    folders,rows,top=extract(root)
    for key,row in zip(KEYS,rows):
        print(key,folders[key],sum(row),row)
    counts=[]
    for phase,data,limits in zip(['Neolithic','Capsian','Oranian'],top,[(.1,1.6),(.6,2.),(2.2,3.6)]):
        labels=[r[-1] for r in data]
        counts.append([labels.count(s) for s in SEASONS])
        print(phase,counts[-1])
        for r in data:
            if classify(r,*limits)!=r[-1]:
                print('printed cutoffs differ',r[0],r[3],r[-1],classify(r,*limits))
    fig,axes=plt.subplots(1,2,figsize=(10,4.2),layout='constrained',sharey=True)
    for i,(name,group) in enumerate([('Neolithic',rows[4:]),('Capsian',rows[:4])]):
        print(name,'limpets',np.sum(group,axis=0))
        alternatives=[group]
        if i==1:
            alternatives=[]
            for j in range(4):
                a=np.array(group)
                a[0,j]-=1
                a[1,j]+=1
                alternatives.append(a.tolist())
        for label,t in [('published',counts[i]),('strict',[[12,0,0,4],[10,1,1,2]][i])]:
            print(name,label,'first overlap as printed, moves W Sp Su A or unchanged, pooled',
                  first_overlap(t,group),[first_overlap(t,g) for g in alternatives],
                  first_overlap(t,[np.sum(group,axis=0).tolist()]))
        if i==1:
            print('without directly dated older winter shell',first_overlap([12,0,1,0],group))
        ks=np.arange(1,11)
        for label,sample,color in [('Topshells',[counts[i]],'#904827'),('Limpets',group,'#006974')]:
            values=np.array([[float(z) for z in bounds(sample,int(k))] for k in ks])*100
            axes[i].fill_between(ks,*values.T,color=color,alpha=.24,label=label)
            axes[i].plot(ks,values,color=color,lw=1)
        for k in ks:
            t=bounds([counts[i]],int(k))[0]
            l=bounds(group,int(k))[1]
            print(name,k,'topshell lower, limpet upper, gap pp',t,l,round(100*float(t-l),4))
        axes[i].set(title=name,xlabel='Maximum sampled shells per trip per taxon',xticks=ks,ylim=(0,100))
        axes[i].legend(frameon=False,loc='lower right')
    axes[0].set_ylabel('Winter share of represented trips (%)')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
