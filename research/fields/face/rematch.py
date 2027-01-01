"""Both contestants leave training together. Only aggregates are printed."""
import sys
import numpy as np
import pandas as pd
import pyreadstat
from ring import controls,metrics

def partitions(ids):
    pairs=np.sort(ids,axis=1)
    for i,j in np.unique(pairs,axis=0):
        test=(pairs[:,0]==i)&(pairs[:,1]==j)
        train=~((ids==i)|(ids==j)).any(axis=1)
        assert not np.intersect1d(ids[train],ids[test]).size
        yield train,test

def predict(X,y,train,test):
    x=X[train]
    b=np.zeros(x.shape[1])
    for _ in range(25):
        p=1/(1+np.exp(-(x@b)))
        step=np.linalg.solve((x.T*(p*(1-p)))@x,x.T@(y[train]-p))
        b+=step
        if abs(step).max()<1e-10:
            return 1/(1+np.exp(-(X[test]@b)))
    raise ArithmeticError('Newton iteration')

def evaluate(ids,y,models):
    pred=np.full((len(y),len(models)),np.nan)
    sizes=[]
    for train,test in partitions(ids):
        sizes.append(train.sum())
        assert np.isnan(pred[test]).all()
        for i,x in enumerate(models.values()):
            pred[test,i]=predict(x,y,train,test)
    assert np.isfinite(pred).all()
    print('bouts people matchups training range',len(y),len(np.unique(ids)),len(sizes),min(sizes),max(sizes))
    weights=(1/np.bincount(ids.ravel())[ids]).sum(axis=1)
    for label,p in zip(models,pred.T):
        loss=(p-y)**2
        print(label,'%.6f %.6f %.6f %.4f'%(loss.mean(),np.average(loss,weights=weights),
              -np.log(np.where(y,p,1-p)).mean(),((p>.5)==y).mean()))

def clock(seconds,n):
    # A common first-attempt rate, calibrated solely on the number without an attempt.
    lo,hi=0.,1.
    for _ in range(80):
        mid=(lo+hi)/2
        if np.exp(-seconds*mid).sum()>n:
            lo=mid
        else:
            hi=mid
    return mid,np.exp(-seconds*mid)

def run(path):
    d,_=pyreadstat.read_sav(path)
    d=d.dropna(subset=['Method']+[p+'_'+k for p in ['Focal','NonFocal'] for k in metrics])
    red=(d.Focal==d.R_Fighter).to_numpy()
    ids=pd.factorize(d[['R_Fighter','B_Fighter']].values.ravel())[0].reshape(-1,2)
    assert (((d.Winner=='Red')==red)==d.Focal_Outcome).all()
    assert np.where(red,d.NonFocal==d.B_Fighter,d.NonFocal==d.R_Fighter).all()
    y=(d.Winner=='Red').to_numpy(float)
    def sides(k):
        a,b=d['Focal_'+k].to_numpy(),d['NonFocal_'+k].to_numpy()
        return np.where(red,a,b),np.where(red,b,a)
    def delta(k):
        a,b=sides(k)
        return a-b
    faces=pd.DataFrame({k:np.column_stack(sides(k)).ravel() for k in metrics},index=ids.ravel())
    assert faces.groupby(level=0).nunique().max().max()==1
    faces=faces.groupby(level=0).first()
    for m,a in zip(metrics[:2],metrics[2:]):
        flip=delta(m)*delta(a)<0
        tie=delta(m)*delta(a)==0
        print(m,'correlation %.3f'%faces[m].corr(faces[a]),'opposite, tied, agree',flip.sum(),tie.sum(),(~(flip|tie)).sum())
    base=np.column_stack([np.ones(len(y))]+[delta(k) for k in controls])
    models={'base':base}
    for k in metrics:
        models[k]=np.column_stack([base,delta(k)])
    both=np.column_stack([base,delta(metrics[0]),delta(metrics[2])])
    models['two brow']=both
    # Reach advantage can change the relevance of face shape on either side.
    reach=delta('Reach_cms')
    a,b=sides('manbrow')
    models['reach context']=np.column_stack([both,reach*(a+b),delta('manbrow')*abs(reach)])
    evaluate(ids,y,models)
    # Post-bout descriptions, never used for prediction.
    attempts=np.column_stack(sides('td_attempted_bout'))
    hits=np.column_stack(sides('sig_str_landed_bout'))
    ko=d.Method.values==2
    valid=np.isfinite(attempts+hits).all(axis=1)
    sec=d.total_fight_time_secs.to_numpy()[valid]
    assert np.isfinite(sec).all() and sec.min()>0
    none=attempts[valid].sum(axis=1)==0
    rate,prob=clock(sec,none.sum())
    print('rate per minute %.4f, expected attempts %.1f, observed %d'%(rate*60,rate*sec.sum(),attempts[valid].sum()))
    for flag,w in [(none,prob),(~none,1-prob)]:
        print('N median sec KO observed expected, observed share expected share',
              flag.sum(),np.median(sec[flag]),ko[valid][flag].sum(),
              '%.2f %.4f %.4f'%(w@ko[valid],ko[valid][flag].mean(),w@ko[valid]/w.sum()))
    for start,end in [(0,180),(180,600),(600,1500)]:
        binmask=(sec>start)&(sec<=end)
        print('seconds through',end,'N, no attempts observed expected',binmask.sum(),none[binmask].sum(),
              '%.2f'%prob[binmask].sum())
    for width in [60,180,300]:
        bands=np.ceil(sec/width)
        w=np.array([none[bands==t].mean() for t in bands])
        assert abs(w.sum()-none.sum())<1e-8
        print('bin seconds',width,'expected KO %.2f'%float(w@ko[valid]))
        for k in [metrics[0],metrics[2]]:
            keep=delta(k)[valid]!=0
            won=(delta(k)[valid]>0)==y[valid]
            u=np.array([none[keep][bands[keep]==t].mean() for t in bands[keep]])
            print(k,'duration bin weighted win %.4f %.4f'%(np.average(won[keep],weights=u),
                                                        np.average(won[keep],weights=1-u)))
    for k in (metrics[0],metrics[2]):
        high=delta(k)>0
        for w in [prob,1-prob]:
            eligible=delta(k)[valid]!=0
            print(k,'duration-only weighted win %.4f'%np.average((high==y)[valid][eligible],weights=w[eligible]))
        for cond in [attempts.sum(axis=1)==0,attempts.sum(axis=1)>0]:
            use=valid&cond&(delta(k)!=0)
            win=high==y
            print(k,'bouts, wider wins, KO loss wider/narrower, mean strikes taken wider/narrower',
                  use.sum(),(use&win).sum(),(use&ko&~win).sum(),(use&ko&win).sum(),
                  '%.2f %.2f'%(np.where(high,hits[:,1],hits[:,0])[use].mean(),
                               np.where(high,hits[:,0],hits[:,1])[use].mean()))
if __name__=='__main__':
    run(sys.argv[1])
