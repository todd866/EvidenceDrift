"""Aggregate comparison of two features in held-fixed decoder runs."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt


def chart(report,out):
    d = {}
    for line in Path(report).read_text().splitlines():
        p = line.split()
        if p[0].startswith(('Fig5','continuous','merger','single')):
            d[p[0]] = 100*int(p[2])/int(p[1]),float(p[8])
    fig,ax = plt.subplots(figsize=(9,5.6),dpi=140)
    fig.subplots_adjust(left=.11,bottom=.18,right=.97,top=.81)
    ink='#183246'
    ax.spines[:].set_visible(False)
    ax.set(xlim=(0,23),ylim=(2.7,10),xticks=range(0,23,2),yticks=range(3,11))
    ax.set_axisbelow(True)
    ax.grid(color='#e5ebee')
    ax.tick_params(length=0,pad=6,colors=ink)
    ax.set_xlabel('Windows scoring below 0.60 for A (%)',labelpad=9,color=ink)
    ax.set_ylabel('Divergence gap per 10,000 bases',labelpad=10,color=ink)
    fig.text(.09,.925,'One history can match the frequency and miss the gap',color=ink,weight='bold',size=16)
    fig.text(.09,.867,'Each line follows one simulated genealogy as local mutation rates become more variable.',color=ink,size=11)
    for key,label,color in [('continuous_migration','Continuous','#006f78'),
                             ('merger_with_stem_migration','Merger','#934927')]:
        pts = [d[key+suffix] for suffix in ('','-cv0.2','-cv0.3')]
        ax.plot(*zip(*pts),color=color,marker='o',lw=2,ms=7)
        for i,(point,tag) in enumerate(zip(pts,['0%','20%','30%'])):
            ax.annotate((label+'   ' if i==0 else '')+tag,point,xytext=(9,0),textcoords='offset points',
                        color=color,va='center',weight='bold')
    for key,label,delta in [('Fig5a','Figure 5a, pooled',(-12,-5)),('Fig5a-MSL','MSL series',(-12,5))]:
        ax.scatter(*d[key],color=ink,s=55,marker='D')
        ax.annotate(label,d[key],xytext=delta,textcoords='offset points',ha='right',va='center',color=ink)
    fig.text(.11,.028,'Labels give the coefficient of variation across 10 kb windows. Diamonds represent plotted markers.',size=9,color=ink)
    fig.savefig(out)


if __name__=='__main__':
    chart(*sys.argv[1:])
