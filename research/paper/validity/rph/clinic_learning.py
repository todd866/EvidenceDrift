"""Leave-state-out validation at a later time. Scores and observations stay local."""
from itertools import combinations
import csv,sys
from pathlib import Path
import numpy as np
from new_patient import read_four,AGES,uncertainty

FEATURES=('Q011','Q019','Q025','Q027')
TARGETS=FEATURES[1:]


def sample(before,after):
    out={}
    for k in sorted(before.keys() & after.keys()):
        rows=[[g[k][q] for q in FEATURES] for g in (before,after)]
        if all(v is not None and v>0 for row in rows for v in row):
            out[k]=np.asarray(rows,dtype=float)/10
    return out


def folds(train,test):
    for state in sorted({k[0] for k in test}):
        held=[k for k in test if k[0]==state]
        ids={k[1] for k in held}
        seen=[k for k in train if k[0]!=state and k[1] not in ids]
        if not seen:
            raise ValueError('no training clinics')
        yield seen,held


def predict(train,test,method):
    from sklearn.linear_model import Ridge
    from sklearn.ensemble import ExtraTreesRegressor
    from sklearn.preprocessing import StandardScaler
    if method=='carry':
        return {k:v[0,1:3] for k,v in test.items()}
    if method not in ('ridge','trees'):
        raise ValueError(method)
    result={}
    for seen,held in folds(train,test):
        rows=np.stack([train[k] for k in seen])
        scale=StandardScaler().fit(rows[:,0])
        x=scale.transform(rows[:,0])
        future=scale.transform([test[k][0] for k in held])
        pred=[]
        for col in (1,2):
            model=Ridge(alpha=10) if method=='ridge' else ExtraTreesRegressor(
                n_estimators=100,min_samples_leaf=8,random_state=2023,n_jobs=1)
            pred.append(model.fit(x,rows[:,1,col]).predict(future))
        result.update(zip(held,np.array(pred).T))
    return result


def score(a,b):
    delta=np.asarray(a)-np.asarray(b)
    return np.where(abs(delta)<1e-6,0,np.sign(delta))


def compare(scores,test):
    blocks={}
    discord=[]
    for state in sorted({k[0] for k in test}):
        within=[]
        for i,j in combinations([k for k in test if k[0]==state],2):
            transfer,new=score(scores[i],scores[j])
            diff=(new-transfer)/2*(test[i][1,1:]-test[j][1,1:])
            within.append(diff)
            if transfer*new<0:
                discord.append(diff)
        if within:
            blocks[state]=np.stack(within)
    allpairs=np.concatenate(list(blocks.values()))
    for q,target in enumerate(TARGETS):
        # uncertainty() expects tenths of a percentage point
        ci=uncertainty([10*b[:,q] for b in blocks.values()])
        rmse=np.sqrt(np.mean([(scores[k]-test[k][1,q+1])**2 for k in test],axis=0))
        yield [target,len(test),len(blocks),len(allpairs),len(discord),
               *(round(float(v),4) for v in (*rmse,allpairs[:,q].mean())),
               round(float(np.mean(discord,axis=0)[q]),4) if discord else '',*ci]


def main(root):
    data=[read_four(root,y) for y in range(2020,2024)]
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('age model train target test blocks pairs disagree rmse_transfer rmse_new gap gap_disagree lo hi drop_min drop_max'.split())
    for age in AGES:
        train,test=[sample(data[y][age],data[y+1][age]) for y in (0,2)]
        for method in ('ridge','carry','trees'):
            for row in compare(predict(train,test,method),test):
                writer.writerow([age,method,len(train)]+row)
            sys.stdout.flush()


if __name__=='__main__':
    main(Path(sys.argv[1]))
