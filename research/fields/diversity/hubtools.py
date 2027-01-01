"""Audit geographic and temporal support for cultural labels in Table S1."""
from hashlib import sha256
from pathlib import Path
from math import asin,cos,radians,sin,sqrt,inf
import re
import sys
import openpyxl
import pymupdf

HASH={'bk/v22.pdf':'ed09ccf809a5cbe7cea0084cc0fb202936a6c1625c674f84367902af982ae2ec',
      'bk/bk.pdf':'3ab7cc0555b1214ee92c53dc135dadcecf7c11c78aa5bb7cb6e909a3d0c4d0ce',
      'bk/vallini':'9fec34057d21b3947d9c46ed5d2fa164f4d1f70b9ffde8e713b3e300893ff351',
      'hub.xlsx':'642f9ae591d7cd6b2fd94bc05842ad0463b98bd2401c39043cbda153eb96c3c1'}
# Zero-based positions in S1 starting on printed page 3.
GROUPS={'Ust_Ishim':(0,4),"Tianyuan":(5,2),"Kostenki14":(8,2),
        'Oase1':(11,6),'GoyetQ116-1':(18,2),'ZlatyKun':(25,5)}


def arc(a,b):
    y,x=map(radians,a)
    v,u=map(radians,b)
    return 12742*asin(sqrt(sin((y-v)/2)**2+cos(y)*cos(v)*sin((x-u)/2)**2))


def span(s):
    if s.startswith('>'):
        return float(s[1:]),inf
    if s.startswith('<'):
        return 0,float(s[1:])
    a=list(map(float,s.strip('~').split('-')))
    return min(a),max(a)


def gap(a,b):
    return max(0,a[0]-b[1],b[0]-a[1])


def read(root):
    for f,h in HASH.items():
        assert sha256((root/f).read_bytes()).hexdigest()==h
    text=(root/'bk/vallini').read_text()
    table=text.split('Sample\tTechno-complex')[1].split('a Attribution')[0]
    main=[r.split('\t') for r in table.splitlines()[1:] if r.strip()]
    assert len(main)==11 and sum(r[1].endswith('a') for r in main)==6
    with pymupdf.open(root/'bk/v22.pdf') as doc:
        t='\n'.join(doc[i].get_text() for i in range(2,6))
    matches=re.findall(r'\n([A-Za-z-]+)\n(?:Russia|Mongolia|China|Romania|Bulgaria|Czech Republic|Belgium|Hungary)\n~?(\d+\.\d+) N,? (\d+\.\s*\d+)(?: E)?\n([><~0-9-]+)',t)
    assert len(matches)==32
    rows=[(label,(float(a),float(b.replace(' ',''))),date) for label,a,b,date in matches]
    with pymupdf.open(root/'bk/bk.pdf') as doc:
        t=doc[8].get_text()
    dates={}
    for key,label in zip(GROUPS,["Ust'Ishim","Tianyuan","Kostenki14","Oase1","Goyet Q116-1"]):
        a,b=re.search(r'(\d\d,\d{3})-(\d\d,\d{3})',t.split(label+' \n')[1]).groups()
        dates[key]=(float(b.replace(',','.')),float(a.replace(',','.')))
    w=openpyxl.load_workbook(root/'hub.xlsx',read_only=True,data_only=True)
    loc={r[4]:r[2:4] for r in list(w['Supplementary Data 2'].values)[3:]}
    w.close()
    with pymupdf.open(root/'bk/v22.pdf') as doc:
        raw=doc[1].get_text()
    a,b=re.search(r'Boker_Tachtit_layer_4\s+IUP\s+Israel\s+([0-9.]+) N, ([0-9.]+) E',raw).groups()
    return rows,dates,loc,(float(a),float(b))


def report(rows,dates,loc,origin):
    results={}
    for key,(i,n) in GROUPS.items():
        category,original,age=rows[i]
        assert category.endswith('a')
        updated=loc.get(key,original)
        print(key,category,age,dates.get(key),'coordinate shift km',round(arc(original,updated),2))
        for label in sorted(set(r[0] for r in rows[i+1:i+n+1])):
            cells=[r for r in rows[i+1:i+n+1] if r[0]==label]
            distances=[arc(original,r[1]) for r in cells]
            alt=[arc(updated,r[1]) for r in cells]
            gaps=[gap(span(age),span(r[2])) for r in cells]
            overlap=[a for a,r in zip(distances,cells) if key in dates and not gap(dates[key],span(r[2]))]
            print(label,'rows / locations',len(cells),len({r[1] for r in cells}),
                  'km',*[round(a,1) for a in distances],'age gaps kyr',*gaps,
                  'updated km',round(min(alt),1),'nearest overlapping km',round(min(overlap),1) if overlap else '-')
            results[key,label]=(distances,alt,overlap)
    print('Boker Tachtit scenario / departure ka / endpoint / km / km per generation at youngest, midpoint, oldest')
    for start in [45,47,50]:
        for key in ['Ust_Ishim','Tianyuan','Bacho_Kiro_IUP']:
            lo,hi=dates[key] if key in dates else (42.58,45.93)
            distance=arc(origin,loc[key])
            print(start,key,round(distance),*[round(pace(distance,start,y),1) for y in [lo,(lo+hi)/2,hi]])
    return results


def pace(distance,start,arrival):
    return distance*25/(1000*(start-arrival)) if start>arrival else inf


def plot(results,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9,4.7))
    for j,((key,label),(ds,alt,over)) in enumerate(results.items()):
        ax.hlines(j,0,max(ds),color='#d5dadf')
        for d in set(ds):
            ax.scatter(d,j,s=65,color='#165f68' if d in over else 'white',edgecolor='#165f68',zorder=3)
        if abs(min(ds)-min(alt))>5:
            ax.scatter(min(alt),j+.18,color='#be4c24',marker='D',s=44,zorder=4)
    ax.set(yticks=range(len(results)),yticklabels=[f'{k.replace("_"," ")}  /  {v}' for k,v in results],
           xlabel='Distance to listed archaeological proxy (km)',title='Which sites supply the tool labels?')
    ax.invert_yaxis()
    ax.spines[['left','top','right']].set_visible(False)
    ax.grid(axis='x',alpha=.2)
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    plot(report(*read(Path(sys.argv[1]))),sys.argv[2])
