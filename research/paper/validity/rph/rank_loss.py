"""Fixed target, different score maps. Test on subsequent state-held-out rates."""
from collections import defaultdict
import csv,hashlib,sys
from pathlib import Path
from itertools import combinations
import numpy as np
from clinic_learning import sample,folds,predict,compare,read_four,AGES,FEATURES,score
from clinic_order import parse

HASH={2022:'3c310519e847ba023c255726852a8093bdeb8169175996f2f3ee8578fc61ce8a',
      2023:'a88c2926fc520b95cba2b37d1096450e85bb13b1d92ee2f7f629d59cdd75f035'}


def diagnosis(root,y):
    f=root/f'dx{y}.csv'
    if hashlib.sha256(f.read_bytes()).hexdigest()!=HASH[y]:
        raise ValueError('unexpected release')
    out=defaultdict(lambda:defaultdict(dict))
    with f.open() as stream:
        for r in csv.DictReader(stream):
            if r['clinicid']=='9999' or r['breakout']!='<35':
                continue
            rec=out[r['filterid']][r['locationabbr'],r['clinicid']]
            if r['questionid'] in rec:
                raise ValueError('duplicate')
            rec[r['questionid']]=parse(r['data_value'])
    if set(out)!={f'F00{i}' for i in range(1,9)} or any(
            set(row)!=set(FEATURES) for g in out.values() for row in g.values()):
        raise ValueError('coverage')
    return out


def calibrate(train,test):
    scores={}
    for seen,held in folds(train,test):
        x,y=np.stack([train[k][:,1:3] for k in seen]).transpose(1,0,2)
        dx=x-x.mean(axis=0)
        ss=(dx*dx).sum(axis=0)
        slope=np.maximum(.001,np.divide((dx*(y-y.mean(axis=0))).sum(axis=0),
                                        ss,out=np.zeros(2),where=ss>0))
        for k in held:
            scores[k]=y.mean(axis=0)+slope*(test[k][0,1:3]-x.mean(axis=0))
        for a,b in combinations(held,2):
            if not np.array_equal(score(scores[a],scores[b]),score(test[a][0,1:3],test[b][0,1:3])):
                raise ValueError('ordering changed')
    return scores


def run(train,test):
    lag=predict(train,test,'carry')
    for method,result in [('affine',calibrate(train,test)),('ridge',predict(train,test,'ridge'))]:
        for index in (0,1):
            joint={k:np.array([lag[k][index],result[k][index]]) for k in lag}
            if len({k[0] for k in test})==len(test):
                errors=[round(float(np.sqrt(np.mean([(joint[k][j]-test[k][1,index+1])**2
                        for k in test]))),4) for j in (0,1)] if test else ["",""]
                yield [method,FEATURES[index+1],len(test),0,0,0]+errors+[""]*6
                continue
            row=list(compare(joint,test))[index]
            yield [method]+row


def report(root):
    output=csv.writer(sys.stdout,lineterminator='\n')
    output.writerow('age target_year filter method target clinics states pairs disagree lag_rmse model_rmse gap gap_disagree lo hi drop_min drop_max'.split())
    data={y:read_four(root,y) for y in range(2020,2024)}
    for age in AGES:
        train=sample(data[2020][age],data[2021][age])
        for y in (2022,2023):
            for row in run(train,sample(data[y-1][age],data[y][age])):
                output.writerow([age,y,'F009']+row)
    train=sample(data[2020]['<35'],data[2021]['<35'])
    old,new=diagnosis(root,2022),diagnosis(root,2023)
    for f in sorted(old):
        for row in run(train,sample(old[f],new[f])):
            output.writerow(['<35',2023,f]+row)


if __name__=='__main__':
    report(Path(sys.argv[1]))
