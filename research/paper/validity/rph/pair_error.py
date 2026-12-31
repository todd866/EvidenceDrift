"""Check the scale of error on the same pairs used to score choices."""
from itertools import combinations
import sys
from pathlib import Path
import numpy as np
from rank_loss import sample,read_four,calibrate,predict,score


def paired(test,methods):
    totals=[]
    for i,j in combinations(test,2):
        if i[0]!=j[0]:
            continue
        truth=test[i][1,2]-test[j][1,2]
        d=np.array([m[i][1]-m[j][1] for m in methods])
        regret=(abs(truth)-score(d,0)*truth)/2
        totals.append(np.stack([(d-truth)**2,regret]))
    mse,regret=np.mean(totals,axis=0)
    return len(totals),np.sqrt(mse),regret


if __name__=='__main__':
    data=[read_four(Path(sys.argv[1]),y)['<35'] for y in range(2020,2024)]
    train=sample(*data[:2])
    for i in (1,2):
        test=sample(*data[i:i+2])
        print(2021+i,paired(test,[predict(train,test,'carry'),calibrate(train,test),
                                   predict(train,test,'ridge')]))
