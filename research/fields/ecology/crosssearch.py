"""Finite-state reconstruction of publicly shared virtual discoveries."""
from itertools import permutations,product
from math import comb,prod,sqrt
from statistics import mean,stdev
from pathlib import Path
import sys
from hashlib import sha256
import openpyxl
import numpy as np
from crosswait import load

BASE=(10,8,6)
NEW=(48,109,188)
# Figure 2, original icons numbered from left to right, starting at zero.
# Each later item is identified by its branch and its order of discovery.
TARGETS=(((0,1,2),('a1',0,4),('a2',4,5)),
         ((3,4,5),('b1',1,2),('b2',3,1)))
END=(('a3','b3','a2'),('a3','b3','b2'))


def menu(base,i,j):
    w=dict(enumerate(base))
    for label,level in zip('ab',(i,j)):
        for t in range(level):
            w[label+str(t+1)]=NEW[t]
    return w


def chance(w,target,mode='sequential',explore=0):
    s=sum(w.values())
    if mode=='sequential':
        p=sum(w[a]/s*w[b]/(s-w[a])*w[c]/(s-w[a]-w[b]) for a,b,c in permutations(target))
    elif mode=='reject':
        # Condition independent weighted draws on three distinct items.
        den=s**3-3*s*sum(x*x for x in w.values())+2*sum(x**3 for x in w.values())
        p=6*prod(w[x] for x in target)/den
    elif mode=='pair':
        # Two distinct picks by one agent. A duplicate from the partner wastes the attempt.
        p=sum(w[a]/s*w[b]/(s-w[a])*w[c]/s for a,b,c in permutations(target))
    elif mode in ('independent','same-risk'):
        p=6*prod(w[x] for x in target)/s**3
    else:
        raise ValueError(mode)
    if mode=='same-risk':
        # Keep the chance of any valid triple fixed. Redistribute only
        # among valid outcomes in the exploratory fraction.
        valid=1-3*sum(x*x for x in w.values())/s**2+2*sum(x**3 for x in w.values())/s**3
    else:
        valid=1
    return (1-explore)*p+explore*valid/comb(len(w),3)


def process(base,mode='sequential',explore=0):
    matrix=np.eye(17)
    # No backwards transitions. Each state is entered at most once.

    for i,j in product(range(4),repeat=2):
        w=menu(base,i,j)
        def p(target):
            return chance(w,target,mode,explore)
        moves={}
        if i<3:
            moves[i+1,j]=p(TARGETS[0][i])
        if j<3:
            moves[i,j+1]=p(TARGETS[1][j])
        rate=sum(moves.values()) if moves else sum(map(p,END))
        assert 0<rate<=1
        row=4*i+j
        matrix[row,row]-=rate
        for (u,v),r in moves.items():
            matrix[row,4*u+v]=r
        if not moves:
            matrix[row,16]=rate
    return matrix


def solve(base,mode='sequential',explore=0):
    mat=process(base,mode,explore)
    times=[0.]*5
    reach=np.zeros(17)
    reach[0]=1.
    for i,j in product(range(4),repeat=2):
        k=4*i+j
        rate=1-mat[k,k]
        reach[k+1:]+=reach[k]*mat[k,k+1:]/rate
        stage=0 if max(i,j)<3 else 1+min(i,j)
        times[stage]+=reach[k]/rate
    assert abs(reach[15]-1)<1e-10
    return times


def rounds(mat,n):
    # Mean completed epoch and mean epochs until either line reaches stage 3.
    q=np.linalg.matrix_power(mat,n)[:16,:16]
    visits=np.linalg.solve((np.eye(16)-q).T,np.eye(16)[0])
    return visits.sum(),sum(visits[4*i+j] for i,j in product(range(3),repeat=2))


def check_early(path,assignments,samples):
    assert sha256(path.read_bytes()).hexdigest()=='5214a135fe5843c8da89abf7bc8e4629422433fe439d672bdc12f1f7b00b0dfc'
    wb=openpyxl.load_workbook(path,read_only=True)
    rows=list(wb.worksheets[0].values)
    wb.close()
    assert rows[0][1]=='didfulavg' and rows[0][5]=='djafulavg'
    levels=np.array([max(i,j) for i,j in product(range(4),repeat=2)]+[4])
    print('mode N row2_observed predicted_range min_max_abs_mean_gap_rows2_to11 minimum_worst_gap_in_model_SE')
    for mode in ('sequential','reject','pair','independent'):
        gaps=np.zeros(len(assignments))
        for n,col in [(53,1),(37,5)]:
            observed=np.array([row[col] for row in rows[2:12]])
            results=[]
            for base in assignments:
                step=np.linalg.matrix_power(process(base,mode),n)
                p=np.eye(17)[0]
                predicted=[]
                for _ in observed:
                    p=p@step
                    m=p@levels
                    se=sqrt(p@((levels-m)**2)/1000)
                    predicted.append((m,se))
                m,se=np.array(predicted).T
                results.append((m[0],max(abs(m-observed)),max(abs(m-observed)/se)))
            v=np.array(results)
            gaps=np.maximum(gaps,v[:,2])
            print(mode,n,observed[0],*(round(float(x),5) for x in
                  (v[:,0].min(),v[:,0].max(),v[:,1].min(),v[:,2].min())))
        for n,sample in samples:
            v=[rounds(process(base,mode),n) for base in assignments]
            avg=np.array([t for t,e in v])
            gaps=np.maximum(gaps,abs(mean(sample)-avg)/(stdev(sample)/sqrt(len(sample))))
            if n in (37,53):
                early=[e for t,e in v]
                print('epoch model',mode,n,'total min max early min max',
                      *(round(float(a),4) for a in (min(avg),max(avg),min(early),max(early))))
        print('min over shared assignments of largest standardized discrepancy',mode,round(float(min(gaps)),4))


def run(path):
    data=load(path)
    print('full network N mean_rounds N_times_mean SE_rounds_scaled')
    samples=[]
    for n,id in sorted([(37,'djaful'),(53,'didful')]+[(n,'ful'+str(n)) for n in (18,26,33,36,39,48)]):
        v=data[id]
        samples.append((n,v))
        print(n,mean(v),round(n*mean(v),3),round(n*stdev(v)/sqrt(len(v)),2))
    assignments=[x+y for x,y in product(permutations(BASE),repeat=2)]
    check_early(path.with_name('S2.xlsx'),assignments,samples)
    print('mode uniform_trial_fraction extrema: before_first3 other0 other1 other2 both3 total share_other0')
    for mode in ('sequential','reject','pair','independent','same-risk'):
        for f in (0,.001,.01,.05,.1,.25,.5,1) if mode=='sequential' else (0,.01,.1):
            results=[]
            for base in assignments:
                v=solve(base,mode,f)
                results.append(v+[sum(v),v[1]/sum(v)])
            print(mode,f,*(f'{min(col):.5f}..{max(col):.5f}' for col in zip(*results)))


if __name__=='__main__':
    run(Path(sys.argv[1]))
