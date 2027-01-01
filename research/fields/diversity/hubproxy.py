"""Reconstruct the west component conditional on published basal fractions."""
from pathlib import Path
import sys
import openpyxl
import numpy as np
from oahub import read, travel, arc, corr
from hubpower import SITES

WEST = ('Sunghir','Krems','Vestonice16','Muierii')
SIX = ('DashtiKozy_BA','Dzharkutan_BA','Geoksyur_C','Gonur_BA','Kashkarchi_BA','SappaliTepe_BA')


def proxy(z,cut):
    return np.where(z < -cut,1.,np.where(z > cut,0.,.5))


def solve(obs,basal,gumuz,west,east):
    br = (obs-basal[:,None]*gumuz)/(1-basal[:,None])
    frac = np.clip((br[:,1]-west)/(east[:,1]-west),0,1)
    w = (1-basal)*(1-frac)
    kb = np.divide(br[:,0]-east[:,0]*frac,1-frac,
                   out=np.full_like(frac,np.nan),where=frac<1)
    return w,kb


def main(root):
    data,_,grid = read(root)
    book = openpyxl.load_workbook(root/'hub.xlsx',read_only=True,data_only=True)
    def table(i):
        return list(book['Supplementary Data '+str(i)].values)[3:]
    das = {r[0]:np.array(r[1:3]) for r in table(3)}
    stat = {r[2]:r[5] for r in table(10)}
    names = np.array([r[0] for r in table(11)])
    basal,k,e,w = np.array([r[1:] for r in table(11)]).T
    sizes = {r[4]:r[0] for r in table(2)}
    members = [r for r in table(1) if r[12] in SIX]
    book.close()
    assert len(members)==len({r[2] for r in members})==34
    assert {r[11] for r in members}=={'NarasimhanPattersonScience2019'}
    z = np.array([stat.get(n,0.) for n in names])
    assert all(n in stat or f==0 for n,f in zip(names,e))
    obs = np.array([das[n] for n in names])
    def model(p,refs=WEST):
        east = das['Onge']+p[:,None]*(das['Han']-das['Onge'])
        return solve(obs,basal,das['Gumuz'],np.mean([das[r][1] for r in refs]),east)
    p = proxy(z,3)
    wr,kr = model(p)
    for label,a,b in [('WEC',wr,w),('KB',kr,k)]:
        np.testing.assert_allclose(a,b,rtol=0,atol=1e-10)
        print(label,len(a),'max error below 1e-10')
    six = np.isin(names,SIX)
    print('group n source labels Z pWEC KB rawK')
    for i in np.flatnonzero(six):
        n = names[i]
        rows = [r for r in members if r[12]==n]
        assert len(rows)==sizes[n]
        print(n,len(rows),len({r[0] for r in rows}),z[i],*(f'{v:.6f}' for v in [w[i],k[i],obs[i,0]]))
    c,x,_ = travel(data[:,1:3],grid,-80,5)
    x = x[arc(SITES,c).argmin(1)]
    base = w>.75
    print('case changed proxies | fixed n upland Hormuz Levant | reselected n upland Hormuz Levant | dropped added')
    def score(label,q,refs=WEST):
        a,b = model(q,refs)
        keep = a>.75
        result = []
        for j in (base,keep):
            result.extend([int(j.sum()),*['%.6f'%r for r in corr(x[:,j],b[j])]])
        print(label,int(sum(p!=q)),*result,int(sum(base&~keep)),int(sum(~base&keep)))
    for cut in [3,1.96,2.5,3.5,4,5]:
        score('cut'+str(cut),proxy(z,cut))
    for omitted in WEST:
        score('omit'+omitted,p,[r for r in WEST if r!=omitted])
    for h in [0,.25,.5,.75,1]:
        score('six'+str(h),np.where(six,h,p))
    print('midpoint groups among six, varying Han weight')
    for h in np.arange(0,1.01,.1):
        q = np.where(six&(p==.5),h,p)
        score('mid%.1f'%h,q)
    print('membership of six above .75 at all-Onge, midpoint and all-Han for six')
    for h in [0,.5,1]:
        a,b = model(np.where(six,h,p))
        print(h,*names[six&(a>.75)])
    from itertools import product
    print('independent midpoint choices, cut, count, Hormuz wins, minimum and maximum upland lead, minimum Hormuz over Levant')
    for threshold in [.70,.725,.75,.775,.80,.825,.85]:
        gaps = []
        for vals in product([0.,.5,1.],repeat=3):
            q = p.copy()
            q[six&(p==.5)] = vals
            a,b = model(q)
            j = a>threshold
            up,sea,lev = corr(x[:,j],b[j])
            gaps.append((up-sea,sea-lev))
        g,h = np.array(gaps).T
        print(threshold,len(g),int(sum(g<0)),*(f'{v:.6f}' for v in [g.min(),g.max(),h.min()]))
    print('published proxies at each distinct membership for thresholds .70-.85, lower bound, n, six retained, upland minus Hormuz')
    for threshold in np.r_[.70,np.sort(w[(w>.70)&(w<=.85)])]:
        j = w>threshold
        up,sea,lev = corr(x[:,j],k[j])
        print(f'{threshold:.7f}',j.sum(),sum(six&j),f'{up-sea:.6f}')
    print('single deletions from baseline, remaining n, upland minus Hormuz')
    for n in SIX:
        j = base&(names!=n)
        up,sea,_ = corr(x[:,j],k[j])
        print(n,j.sum(),f'{up-sea:.6f}')
    if len(sys.argv)>2:
        import matplotlib.pyplot as plt
        grid = np.r_[.70,np.sort(w[(w>.70)&(w<=.85)]),.85]
        gaps = []
        for t in grid:
            j = w>t
            up,sea,_ = corr(x[:,j],k[j])
            gaps.append(up-sea)
        fig,ax = plt.subplots(figsize=(9,4))
        ax.step(grid*100,gaps,where='post',color='#233e51',lw=1.6)
        for pos,color in [(True,'#d7893c'),(False,'#11837f')]:
            ax.fill_between(grid*100,0,(np.maximum if pos else np.minimum)(gaps,0),step='post',color=color,alpha=.64)
        ax.axhline(0,color='#233e51',lw=.8)
        ax.axvline(75,color='#555555',ls='--',lw=1)
        ax.text(75.16,.0042,'Published cutoff')
        ax.text(70.2,.0038,'Uplands ahead',color='#924315',weight='bold')
        ax.text(80,-.005,'Hormuz ahead',color='#006960',weight='bold')
        ax.set(xlim=(70,85),ylim=(-.007,.0055),xlabel='Minimum estimated West Eurasian component (%)',ylabel='Difference in correlation')
        ax.set_title('Which location leads depends on which groups enter',loc='left',weight='bold',pad=10)
        ax.spines[['top','right']].set_visible(False)
        fig.tight_layout()
        fig.savefig(sys.argv[2],dpi=125)


if __name__=='__main__':
    main(Path(sys.argv[1]))
