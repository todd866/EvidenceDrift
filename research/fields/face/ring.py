"""Aggregate reanalysis. Participant keys used only to group observations."""
import sys
import numpy as np
import pandas as pd
import pyreadstat

metrics=['manbrow','manlid','FWHRbrow','FWHRlid']
controls=['Height_cms','Weight_lbs','Reach_cms','age']
def scoresum(key,score):
    code=pd.factorize(key)[0]
    assert code.min()>=0
    return np.bincount(code,weights=score)

def variance(a,b,score):
    # Each ordered pair of observations with at least one shared participant counts once.
    assert np.all(a!=b)
    people=scoresum(np.r_[a,b],np.tile(score,2))
    pair=scoresum(pd.MultiIndex.from_arrays([np.minimum(a,b),np.maximum(a,b)]),score)
    return people@people-pair@pair

def fit(df,y,x,adjust=True,corner=False):
    cols=[x,'opp_'+x]+(controls+['opp_'+k for k in controls] if adjust else [])
    if corner:
        cols.append('red')
    z=df[cols].to_numpy()
    z=(z-z.mean(0))/z.std(0)
    X=np.column_stack([np.ones(len(z)),z])
    inv=np.linalg.pinv(X)
    target=df[y].to_numpy()
    beta=inv@target
    score=inv[1]*(target-X@beta)
    se=np.sqrt(variance(df.a.values,df.b.values,score))
    return '%.2f [%.2f,%.2f]'%(beta[1],beta[1]-1.96*se,beta[1]+1.96*se)

def run(path):
    d,_=pyreadstat.read_sav(path)
    print('file rows',len(d))
    d=d.dropna(subset=[p+'_'+x for p in ['Focal','NonFocal'] for x in metrics])
    print('both faces all measures',len(d),'methods',d.Method.value_counts().to_dict())
    complete=d
    d=d.dropna(subset=['Method'])
    assert (((d.Winner=='Red')==(d.R_Fighter==d.Focal))==d.Focal_Outcome).all()
    assert ((d.Method==2)==(d.finish=='KO/TKO')).all()
    def side(p,q,win):
        out=pd.DataFrame({'a':d[p],'b':d[q],'red':(d[p]==d.R_Fighter).astype(int),'win':100*win,'lossKO':100*(1-win)*(d.Method==2),
                          'taken':d[q+'_sig_str_landed_bout'],'takedowns':d[p+'_td_landed_bout']})
        for x in metrics+controls:
            out[x]=d[p+'_'+x]
            out['opp_'+x]=d[q+'_'+x]
        return out
    data=pd.concat([side('Focal','NonFocal',d.Focal_Outcome),side('NonFocal','Focal',1-d.Focal_Outcome)],ignore_index=True)
    data[['a','b']]=pd.factorize(data[['a','b']].values.ravel())[0].reshape(-1,2)
    assert data.groupby('a')[metrics].nunique().max().max()==1
    assert data.win.sum()==100*len(d) and data.lossKO.sum()==100*(d.Method==2).sum()
    data['lossOther']=100-data.win-data.lossKO
    print('contests, participants, mean lossKO %',len(d),data.a.nunique(),round(data.lossKO.mean(),2))
    sub=data.dropna(subset=['taken','takedowns'])
    assert len(sub)==2*d[['Focal_sig_str_landed_bout','NonFocal_sig_str_landed_bout','Focal_td_landed_bout','NonFocal_td_landed_bout']].dropna().shape[0]
    print('with counts, participants, mean lossKO %',len(sub)//2,sub.a.nunique(),round(sub.lossKO.mean(),2))
    for k in metrics:
        print(k,'SD %.3f'%data[k].std(ddof=0),'KO unadjusted',fit(data,'lossKO',k,False),
              'adjusted',fit(data,'lossKO',k),'win',fit(data,'win',k))
        print('count subset KO',fit(sub,'lossKO',k),'taken',fit(sub,'taken',k),'takedowns',fit(sub,'takedowns',k))
        cut=data[(abs(data[k]-data[k].mean())<=3*data[k].std()) & (abs(data['opp_'+k]-data[k].mean())<=3*data[k].std())]
        print('within 3 SD',len(cut)//2,fit(cut,'lossKO',k),'win',fit(cut,'win',k),'full sample other loss',fit(data,'lossOther',k))
        print('corner adjusted',k,'win',fit(data,'win',k,corner=True),'KO',fit(data,'lossKO',k,corner=True))
    d=complete
    assert (((d.Winner=='Red')==(d.R_Fighter==d.Focal))==d.Focal_Outcome).all()
    full=pd.concat([side('Focal','NonFocal',d.Focal_Outcome),side('NonFocal','Focal',1-d.Focal_Outcome)],ignore_index=True)
    full[['a','b']]=pd.factorize(full[['a','b']].values.ravel())[0].reshape(-1,2)
    for k in metrics:
        print('all face-complete win',k,fit(full,'win',k),'ratio only',fit(full,'win',k,False))
if __name__=='__main__':
    run(sys.argv[1])
