"""Figure and appendix sensitivity. Arm order is sertraline, placebo."""
from remission import extract,certify
from hashlib import sha256
from pathlib import Path
from itertools import product
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.stats import norm
def paired(n,a,b,h):
    # Positive, negative or missing on each questionnaire. Require that a
    # strict yes is a broad yes when both use the same score record.
    # 0=missing,1=above both,2=broad only,3=both. BDI and improvement are
    # coded as -1 missing, 0 no, 1 yes.
    pats=list(product(range(4),(-1,0,1),(-1,0,1)))
    A=np.array([[int(p[0]==i) for p in pats] for i in range(4)]+
               [[int(p[j]==i) for p in pats] for j in (1,2) for i in (1,0)])
    bvec=np.array([n-sum(a),a[1],a[0]-h,h,*b[0],*b[1]])
    assert np.min(bvec)>=0
    def interval(f):
        c=np.array([int(f(*p)) for p in pats])
        vals=[]
        for s in (1,-1):
            result=milp(s*c,integrality=np.ones(len(c)),bounds=Bounds(0,n),
                        constraints=LinearConstraint(A,bvec,bvec),options={'mip_rel_gap':0})
            assert result.success
            v=np.rint(result.x).astype(int)
            assert min(v)>=0 and np.array_equal(A@v,bvec)
            vals.append(int(c@v))
        return vals
    return [interval(f) for f in (
        lambda x,y,z:x>=2 and z==0,lambda x,y,z:x in (1,2) and z==1,
        lambda x,y,z:x==2 and z==1,lambda x,y,z:x==2 and z==0,
        lambda x,y,z:x>=2 and y==1 and z==1,lambda x,y,z:x==3 and y==1 and z==1)]

def compare(a,b):
    p=a[0]/sum(a)
    q=b[0]/sum(b)
    def w(r,n):
        z=norm.ppf(.975)
        center=(r+z*z/(2*n))/(1+z*z/n)
        h=z*np.sqrt(r*(1-r)/n+z*z/(4*n*n))/(1+z*z/n)
        return center-h,center+h
    l,u=w(p,sum(a))
    v,t=w(q,sum(b))
    return [round(float(x*100),3) for x in [p-q,p-q-np.hypot(p-l,t-q),p-q+np.hypot(u-p,q-v)]]

if __name__=='__main__':
    for name,digest in [('gr1.jpg','7d115c32c3ca36a8d47cf47e5a7373a266a2cadcb06f2bb708350d768df3ee8f'),
                        ('mmc1.pdf','823c5a490e72cb57c0b0b11fef5a84f3ba357022285501b171bc6ee7f38173fd')]:
        assert sha256(Path('panda-'+name).read_bytes()).hexdigest()==digest
    r=extract()
    print('Each visit: opposite scales, any disagreement, positive on all. Raw RD 95% limits in points.')
    for week,n,h in [(2,(279,292),(56,44)),(6,(267,285),(92,80)),(12,(264,265),(117,92))]:
        margins=[[r[week,a,q] for q in range(3)] for a in range(2)]
        results=[certify(size,m) for size,m in zip(n,margins)]
        print(week,*results,'combined',np.sum(results,axis=0).tolist())
        for i,name in enumerate(('PHQ','BDI','improved')):
            print(name,compare(margins[0][i],margins[1][i]))
        totals=(267,285) if week==6 else tuple(sum(m[0]) for m in margins)
        strict=[(y,t-y) for y,t in zip(h,totals)]
        print('S17',compare(*strict),'positive loss',sum(m[0][0] for m in margins)-sum(h))
        if week!=6:
            print('broad+ worse/same; strict- better; switch better; switch worse/same; broad triple; strict triple')
            print(np.sum([paired(size,m[0],m[1:],y) for size,m,y in zip(n,margins,h)],axis=0).tolist())
            print('difference in middle-band proportions',compare(*[(m[0][0]-y,t-m[0][0]+y) for m,y,t in zip(margins,h,totals)]))
