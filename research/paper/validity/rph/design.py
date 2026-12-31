"""Exact certificates for contrasts in a user-specified additive design."""
from fractions import Fraction as F
from itertools import product
from contrast import TRIALS,difference


def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)),F(0))


def unit(n,i):
    return tuple(F(i==j) for j in range(n))


def reduce_system(A,b):
    if not A or not A[0] or any(len(row)!=len(A[0]) for row in A):
        raise ValueError('empty or ragged matrix')
    if any(type(v) not in (int,F) for r in [*A,b] for v in r):
        raise TypeError('supply exact coefficients')
    rows=[list(map(F,(*row,y))) for row,y in zip(A,b,strict=True)]
    piv=[]
    for j in range(len(A[0])):
        k=len(piv)
        pick=next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if pick is None:
            continue
        rows[k],rows[pick]=rows[pick],rows[k]
        rows[k]=[v/rows[k][j] for v in rows[k]]
        for i in range(len(rows)):
            if i!=k and rows[i][j]:
                rows[i]=[v-rows[i][j]*w for v,w in zip(rows[i],rows[k])]
        piv.append(j)
    if any(r[-1] for r in rows[len(piv):]):
        return len(piv),None
    x=[F(0)]*len(A[0])
    for j,r in zip(piv,rows):
        x[j]=r[-1]
    return len(piv),tuple(x)


def verify(A,t,kind,x):
    if kind=='recover':
        return len(x)==len(A) and tuple(dot(x,c) for c in zip(*A,strict=True))==tuple(t)
    return (kind=='free' and len(x)==len(t) and dot(x,t)==1 and
            all(dot(row,x)==0 for row in A))


def certificate(A,t):
    if not A or not t:
        raise ValueError('empty design')
    rank,x=reduce_system(list(zip(*A,strict=True)),t)
    kind='recover'
    if x is None:
        kind='free'
        _,x=reduce_system([*A,t],[0]*len(A)+[1])
    if x is None or not verify(A,t,kind,x):
        raise ArithmeticError('certificate failed')
    return rank,kind,x


COLS=('visit6','visit12','refill','community','point','SA_package')
# Figure 8, then two additional comparisons vs the same facility arms.
ROWS={'Z6':(0,1,1,1,0,0),'L6':(0,1,1,1,1,0),
      'I6':(1,0,1,0,0,0),'S6':(0,0,1,0,0,1),
      'Z3':(0,1,0,1,0,0),'L3':(0,1,0,1,0,0)}


def design(expand=True,local=''):
    labels=list(ROWS)[:6 if expand else 4]
    cols=COLS+tuple(c+'_shift' for c in local)
    A=[ROWS[k]+tuple(int(k==c+'6') for c in local) for k in labels]
    targets={k:unit(len(cols),i) for i,k in enumerate(COLS[:3])}
    targets['annual-six']=(-1,1)+(0,)*(len(cols)-2)
    for c in local:
        targets[c+' refill']=tuple(a+b for a,b in zip(targets['refill'],
                                                     unit(len(cols),cols.index(c+'_shift'))))
    return labels,cols,A,targets


def additions(A,t):
    # Potential new comparisons at fixed three-month supply, holding all
    # nuisance terms fixed. This is algebraic sufficiency only.
    for visits,community in product((3,6,12),(0,1)):
        if visits==3 and not community:
            continue
        row=(int(visits==6),int(visits==12),0,community)+(0,)*(len(t)-4)
        if certificate([*A,row],t)[1]=='recover':
            yield visits,community


def observed():
    y={}
    for country,(f,c,s) in TRIALS.items():
        y[country[0]+'6']=difference(s,f)[0]
        y[country[0]+'3']=difference(c,f)[0]
    y['I6']=F(2729,3099)-F(2356,2896)
    y['S6']=F(905,977)-F(1098,1173)
    return y


if __name__=='__main__':
    y=observed()
    for expand,local in [(False,''),(True,''),(True,'Z'),(True,'LIS')]:
        labels,cols,A,targets=design(expand,local)
        print(labels,cols)
        for name,t in targets.items():
            rank,kind,x=certificate(A,t)
            print(rank,name,kind,{l:str(v) for l,v in zip(labels if kind=='recover' else cols,x) if v})
        print('new arms vs quarterly facility',list(additions(A,targets['annual-six'])))
    print('Z3 minus L3, points',float(100*(y['Z3']-y['L3'])))
    for c in 'ZL':
        print(c,'refill and inferred visit6, points',*(float(100*v) for v in
            (y['Z6']-y[c+'3'],y['I6']-y['Z6']+y[c+'3'])))
