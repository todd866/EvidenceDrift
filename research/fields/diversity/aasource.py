"""Continuous extension of Buran-Kaya III Supplementary Data 4."""
from pathlib import Path
import sys
from hashlib import sha256
from statistics import mean
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

def parse(path):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()=='6740a8750687412be6ce67b280ab700ce6098e81d4ac145a8a19244475e63282'
    raw=b.decode().split('Table 2 Results of stable isotope analyses')[1]
    t2,t3=raw.split('Table 3 Quantitative evaluation')
    rows=[line.split('\t') for line in t2.splitlines() if line.startswith('BK3-')]
    assert len(rows)==21
    data={r[0]:(float(r[8]),float(r[9]),float(r[10]),float(r[11]),r[1])
          for r in rows if r[9] and r[10]}
    grid={}
    for line in t3.split('Indicated percentages')[0].splitlines():
        if line.startswith('BK3-'):
            code=line.split('\t')[0]
        if line.startswith('TP(C3)'):
            fields=line.replace(' ','').split('\t')
            for q,v in enumerate(fields[1:3],3):
                grid[code,float(fields[0].split('=')[1])-2,q]=None if v=='n/a' else float(v)
    assert len(grid)==18 and len(data)==19
    return data,grid

def aquatic(gap,meat,q=3,plant=-.8,step=7.6):
    # meat and aquatic contributions each expressed as a share of the whole
    return (gap-plant-step*meat)/(3.4+step*(q-1)-plant)

def fixed_land(gap,ratio,q):
    # ratio is the share of terrestrial protein from herbivores
    land=-.8+7.6*ratio
    return (gap-land)/(3.4+7.6*(q-1)-land)

def report(data,grid):
    people={k:round(v[2]-v[1],5) for k,v in data.items() if v[-1]=='Homo sapiens'}
    herb=[v for v in data.values() if v[-1].startswith(('Mammuthus','Cervus','Saiga','Equus','Lepus'))]
    assert len(herb)==10 and len(people)==3
    print('sample, bulk nitrogen, Glu-Phe, terrestrial TP')
    for k,g in people.items():print(k,data[k][0],g,round(1+(g+8.4)/7.6,3))
    print('table 3: sample, land meat fraction, aquatic TP, printed %, recalculated %, gap implied')
    for (k,r,q),v in grid.items():
        a=fixed_land(people[k],r,q)
        if v is None:
            assert a<0
            print(k,r,q,'n/a negative')
        else:
            d=(-.8+7.6*r)*(1-v/100)+(3.4+7.6*(q-1))*v/100
            assert abs(d-people[k])<.1
            print(k,r,q,v,round(100*a,3),round(d,4))
    print('herbivores: plant endpoint, bulk, mean Glu-Phe, mean TP minus 2, mean absolute error')
    gaps=[v[2]-v[1] for v in herb]
    for plant in [-.8,1.,mean(gaps)]:
        print(round(plant,3),round(mean(v[0] for v in herb),3),round(mean(gaps),3),
              round((mean(gaps)-plant)/7.6,3),round(mean(abs(g-plant)/7.6 for g in gaps),3))
    print('sample / plant endpoint / aquatic TP / meat at 10% aquatic (negative infeasible) / aquatic at 20% meat / plants / meat with no aquatic')
    for k,g in people.items():
        for plant in [-.8,1.,mean(gaps)]:
            for q in (3,4):
                limit=(g-.9*plant-.1*(3.4+7.6*(q-1)))/7.6
                a=aquatic(g,.2,q,plant)
                print(k,round(plant,3),q,*[round(x*100,2) for x in (limit,a,.8-a,(g-plant)/7.6)])
    return people

def plot(people,path):
    fig,axes=plt.subplots(1,2,figsize=(10,4.7),sharey=True)
    for ax,q in zip(axes,(3,4)):
        ax.axhline(.1,color='#595f65',ls='--',lw=1)
        ax.axvline(.2,color='#a3a7af',ls=':',lw=1)
        for (k,g),color in zip(people.items(),['#03675e','#bb5424','#39479a']):
            ax.plot([0,(g+.8)/7.6],[aquatic(g,0,q),0],lw=2,color=color,label=k)
            ax.scatter([.2],[aquatic(g,.2,q)],s=36,color=color,zorder=3)
        ax.set(xlim=(0,.65),ylim=(0,.26),title=['Eating aquatic herbivores','Eating aquatic carnivores'][q-3])
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        ax.xaxis.set_major_formatter(PercentFormatter(1))
        ax.spines[['top','right']].set_visible(False)
    axes[0].set_ylabel('Aquatic share')
    axes[1].legend(frameon=False)
    fig.supxlabel('Land herbivore share of all protein',fontsize=11,y=.055)
    fig.suptitle('Many diets give the same amino acid difference',fontweight='bold')
    fig.subplots_adjust(left=.09,right=.98,bottom=.2,top=.81,wspace=.10)
    fig.savefig(path,dpi=150)
    plt.close(fig)

if __name__=='__main__':plot(report(*parse(sys.argv[1])),sys.argv[2])
