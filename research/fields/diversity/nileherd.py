"""Aggregate comparison of published Table 12 rows, no individual output."""
from pathlib import Path
from hashlib import sha256
from statistics import median
import sys
import openpyxl

E,L,D,M='NUE001','Levant_Chalcolithic','Dinka.DG','Ethiopia_4500BP.SG'
PN={'Kenya_EarlyPastoralN','Kenya_PastoralN','Kenya_PastoralN_Elmenteitan','Tanzania_PN'}
WIDE=PN|{'Kenya_IA_Pastoral','Tanzania_PN_IA'}


def read(root):
    path=root/'niletime.xlsx'
    assert sha256(path.read_bytes()).hexdigest()=='25dcdf641bb9123f10ce29f8999b408b45b08ee170f26ddf0e4ef11073f18eda'
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    data={}
    for pop,i,p,*r in book['qpAdm East Africa'].iter_rows(min_row=5,values_only=True):
        group,n,rows=data.setdefault(i,(pop,r[-1],{}))
        assert group==pop and n==r[-1]
        if p=='NA':
            assert r[:3]==['NA']*3 and not rows
            continue
        v={s:(x,se) for s,x,se in zip(r[:3],r[3:6],r[6:9]) if s!='NA'}
        key=frozenset(v)
        assert .05<p<=1 and key and key not in rows
        assert abs(sum(x for x,_ in v.values())-1)<1e-6 and min(x for x,_ in v.values())>0
        rows[key]=(p,v)
    book.close()
    return list(data.values())


def classify(rows,cut=.05,other=None):
    keep={k for k,(p,_) in rows.items() if p>cut}
    def partners(s,t):
        return {k-{s} for k in keep if s in k and t not in k
                and (other is None or k-{s}==other)}
    a,b=partners(E,L),partners(L,E)
    return (bool(keep),bool(a),bool(b),bool(a&b),
            any(not k&{E,L} for k in keep),any({E,L}<=k for k in keep))


def counts(data,**kw):
    flags=[classify(r,**kw) for _,_,r in data]
    return (len(data),*map(sum,zip(*flags)),sum(a and b for _,a,b,*_ in flags))


def errors(v):
    assert set(v)=={E,L,D}
    a,b,c=[100*v[k][1] for k in (E,L,D)]
    assert abs(a-b)<=c<=a+b
    diff=(2*a*a+2*b*b-c*c)**.5
    return c,a,b,diff,diff/c,(c*c-a*a-b*b)/(2*a*b)


def joint(data):
    return [errors(v) for _,_,rows in data for k,(_,v) in rows.items() if {E,L}<=k]


def chart(values,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9,3.8))
    for j,(column,label,color) in enumerate(zip(zip(*values),
          ['Sum','Nuwayrat','Levant','Difference'],['#04766b','#486086','#486086','#a64a25'])):
        lo,mid,hi=min(column),median(column),max(column)
        ax.plot([lo,hi],[j,j],lw=6,color=color,solid_capstyle='round')
        ax.scatter(mid,j,color='white',edgecolor=color,s=64,zorder=3)
        ax.text(hi+4,j,f'{lo:.1f}–{hi:.1f}',va='center')
    ax.set(yticks=range(4),yticklabels=['Sum','Nuwayrat','Levant','Difference'],
           ylim=(3.6,-.6),xlim=(0,160),xlabel='Standard error in percentage points')
    ax.set_title('Seven Pastoral Neolithic joint fits   /   range and median',loc='left',pad=14)
    ax.spines[['top','right','left']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    data=read(Path(sys.argv[1]))
    pn=[r for r in data if r[0] in PN]
    print('targets any Egypt-alone Levant-alone matched neither-model joint both-alone')
    for name,g in [('PN',pn),('expanded',[r for r in data if r[0] in WIDE]),('all',data)]:
        print(name,*counts(g),'rows',sum(len(r) for _,_,r in g))
    for t in [.1,.2]:
        print('PN p >',t,*counts(pn,cut=t))
    for background in [{M,D},{D}]:
        print('PN',sorted(background),*counts(pn,other=background))
    for g in [sorted(pn,key=lambda r:r[1])[:14],sorted(pn,key=lambda r:r[1])[14:]]:
        print('PN SNPs',min(r[1] for r in g),max(r[1] for r in g),*counts(g))
    vals=joint(pn)
    for name,col in zip(['sum','Egypt','Levant','difference','ratio','correlation'],zip(*vals)):
        print(name,'min median max',*(f'{f(col):.6f}' for f in (min,median,max)))
    chart(vals,sys.argv[2])
    shifts=[]
    for _,_,rows in pn:
        a,b=[frozenset([s,M,D]) for s in (E,L)]
        if a in rows and b in rows:
            shifts.append(100*(rows[a][1][E][0]-rows[b][1][L][0]))
    print('matched with Mota and Dinka, Egypt minus Levant pp',len(shifts),
          *(f'{f(shifts):.4f}' for f in (min,median,max)))
