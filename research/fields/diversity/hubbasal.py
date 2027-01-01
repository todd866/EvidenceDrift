"""What changes when the unsampled basal reference moves?"""
from pathlib import Path
import sys
import openpyxl
import numpy as np
from oahub import read, travel, arc, corr
from hubpower import SITES
from hubproxy import WEST, proxy, solve


def shares(u,baseline,ref):
    if ref>=baseline:
        raise ValueError('basal reference must lie below baseline')
    return np.maximum(0,(baseline-u)/(baseline-ref))


def move(ref,pivot,factor):
    return pivot+(ref-pivot)/factor


def main(root,out):
    data,_,grid = read(root)
    book = openpyxl.load_workbook(root/'hub.xlsx',read_only=True,data_only=True)
    def table(i):
        return list(book['Supplementary Data '+str(i)].values)[3:]
    das = {r[0]:np.array(r[1:]) for r in table(3)}
    stat = {r[2]:r[5] for r in table(10)}
    names = [r[0] for r in table(11)]
    basal,k,e,w = np.array([r[1:] for r in table(11)]).T
    book.close()
    obs = np.array([das[n] for n in names])
    ref = das['Gumuz']
    nat,gan = (names.index(n) for n in ('Natufian_EpiP','GanjDareh_N'))
    u = (obs[nat,2]-basal[nat]*ref[2])/(1-basal[nat])
    west = np.mean([das[r][1] for r in WEST])
    p = proxy(np.array([stat.get(n,0.) for n in names]),3)
    east = das['Onge']+p[:,None]*(das['Han']-das['Onge'])
    def model(r,baseline=u):
        b = shares(obs[:,2],baseline,r[2])
        assert b.max()<1
        a,y = solve(obs[:,:2],b,r[:2],west,east[:,:2])
        return b,a,y
    for actual,target in zip(model(ref),(basal,w,k)):
        np.testing.assert_allclose(actual,target,atol=1e-10,rtol=0)
    print('baseline %.12f, positive shares %d, Natufian/Ganj %.5f'%(u,sum(basal>0),basal[nat]/basal[gan]))
    for idx,lo,mid,hi in [(nat,.36,.44,.52),(gan,.42,.48,.54)]:
        print(names[idx],'basal, multipliers for external targets',basal[idx],*(round(q/basal[idx],5) for q in (lo,mid,hi)))
    c,x,_ = travel(data[:,1:3],grid,-80,5)
    x = x[arc(SITES,c).argmin(1)]
    base = w>.75
    def report(label,r,baseline=u):
        b,a,y = model(r,baseline)
        keep = a>.75
        scores = []
        for j in (base,keep):
            assert np.isfinite(y[j]).all()
            scores.append(corr(x[:,j],y[j]))
        print(label,'%.4f %.4f'%(b[nat],b[gan]),keep.sum(),sum(keep&(data[:,0]>5000)),
              *('%.5f'%v for v in np.ravel(scores)))
        return keep.sum(),*np.ravel(scores)
    print('ref Natufian Ganj n n>5ka | fixed upland Hormuz Levant | reselected upland Hormuz Levant')
    for n in sorted(das):
        if das[n][2]<.45:
            report(n,das[n])
    results = {}
    factors = np.arange(10,31)/10
    for pivot in [.53,.535,.54,.545,.55]:
        results[pivot] = np.array([report(f'{pivot:.3f}x{m:.1f}',move(ref,np.array([pivot,west,u]),m))
                                  for m in factors])
    plot(factors,results,out)
    print('alternative U baselines, reference Gumuz')
    for n in WEST:
        report(f'{n}-{das[n][2]:.6f}',ref,das[n][2])
    gap = obs[gan,2]-obs[nat,2]
    print('U gap, smallest U baseline covering both one-error bands',gap,obs[gan,2]+.42*gap/.10)
    print('maximum U in table 3 excluding Ust Ishim',max(v[2] for n,v in das.items() if n!='Ust_Ishim'))
    print('scaling Natufian to .44, projected values')
    for name in ['Natufian_EpiP','GanjDareh_N','TepeAbdulHosein_N','Wezmeh_N']:
        i = names.index(name)
        print(name,round(basal[i],5),round(basal[i]*.44/basal[nat],5))
    m = np.concatenate(list(results.values()))
    for i in (0,3):
        diff = m[:,i+2]-m[:,i+3]
        print('Hormuz minus Levant range',round(min(diff),5),round(max(diff),5))


def plot(factors,results,out):
    import matplotlib.pyplot as plt
    fig,(ax,bx) = plt.subplots(1,2,sharey=True,figsize=(10,4))
    for pivot,m in results.items():
        ax.plot(factors,m[:,2]-m[:,3],label=f'{pivot:.3f}')
        bx.plot(factors,m[:,5]-m[:,6])
    for a,title in zip((ax,bx),('Same 81 groups','Reapply the 75% rule')):
        a.axhline(0,color='#687387',lw=.8)
        a.set(title=title,xlabel='Multiplier on basal share',xlim=(1,3))
        a.spines[['top','right']].set_visible(False)
    ax.set_ylabel('Hormuz minus Levant correlation')
    ax.legend(title='K pivot',frameon=False,fontsize=8)
    fig.tight_layout()
    fig.savefig(out,dpi=120)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
