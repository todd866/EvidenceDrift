"""Bivariate binomial-logit reconstruction of Figure 2. See BIVARIATE.md."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logsumexp,roots_hermitenorm
from scipy.stats import norm
s=[(87,79,93),(57,47,67),(78,69,86),(78,69,86),(100,96,100),(96,90,99),(95,89,98),(83,74,90),(100,96,100),(100,96,100),(66,56,75),(94,87,98),(85,76,91),(71,61,80),(94,87,98),(65,55,74),(100,96,100)]
c=[(90,82,95),(69,59,78),(75,65,83),(89,81,94),(74,64,82),(96,90,99),(97,91,99),(80,71,87),(60,50,70),(51,41,61),(69,59,78),(100,96,100),(70,60,79),(43,33,53),(100,96,100),(82,73,89),(90,82,95)]
def model(Y,N,k):
    nodes,weights=roots_hermitenorm(k)
    grid=np.array(np.meshgrid(nodes,nodes)).reshape(2,-1).T
    lw=np.log(np.outer(weights,weights).ravel())+.5*(grid**2).sum(1)-np.log(2*np.pi)
    def loss(t):
        mu=t[:2]
        sd=np.exp(t[2:4])
        rho=np.tanh(t[4])
        V=np.outer(sd,sd)*np.array([[1,rho],[rho,1]])
        P=np.linalg.inv(V)
        # Posterior modes and inverse curvatures for adaptive quadrature.
        z=np.log((Y+.5)/(N-Y+.5))
        for _ in range(25):
            p=expit(z)
            H=P+np.eye(2)*(N*p*(1-p))[:,:,None]
            D=np.linalg.inv(H)
            delta=np.einsum('nij,nj->ni',D,Y-N*p-(z-mu)@P)
            if np.max(abs(delta))<1e-10:break
            z+=np.clip(delta,-1,1)
        else:raise ArithmeticError("mode did not converge")
        x=z[:,None,:]+grid@np.linalg.cholesky(D).transpose(0,2,1)
        logkernel=(Y[:,None,:]*x-N[:,None,:]*np.logaddexp(0,x)-.5*((x-mu)@P)*(x-mu)).sum(2)
        return -np.sum(logsumexp(logkernel+lw,axis=1)+.5*(np.linalg.slogdet(D)[1]-np.linalg.slogdet(V)[1]))
    if np.all(N==1):
        # Independent symmetric logits give one half per Bernoulli outcome.
        np.testing.assert_allclose(loss(np.zeros(5)),len(Y)*np.log(4),atol=1e-9,rtol=0)
        return
    fit=minimize(loss,[2.5,1.7,.6,.2,0],method='L-BFGS-B',bounds=[(-6,7)]*2+[(-3,2)]*2+[(-2,2)],
                 options={'maxls':70,'ftol':1e-13,'gtol':1e-6,'eps':1e-6})
    assert fit.success and max(abs(fit.jac))<.002
    t=fit.x
    steps=np.eye(5)*.0005
    H=np.array([[(loss(t+a+b)-loss(t+a-b)-loss(t-a+b)+loss(t-a-b))/1e-6
                  for a in steps] for b in steps])
    assert np.linalg.eigvalsh(H).min()>0
    cov=np.linalg.inv(H)[:2,:2]
    ans=[]
    for v,trans in [(np.array([1,0]),expit),(np.array([0,1]),expit),(np.ones(2),np.exp)]:
        ans.append(trans(t[:2]@v+np.array([0,-1,1])*norm.ppf(.975)*np.sqrt(v@cov@v)))
    u,w=expit(t[:2])
    for r,v in [(u/(1-w),np.array([1-u,w])),((1-u)/w,np.array([-u,w-1]))]:
        ans.append(r*np.exp(np.array([0,-1,1])*norm.ppf(.975)*np.sqrt(v@cov@v)))
    return np.array(ans)

if __name__ == "__main__":
    Y=np.array([[a[0],b[0]] for a,b in zip(s,c,strict=True)],dtype=float)
    N=np.full_like(Y,100.)

    assert Y.shape==(17,2)
    model(np.array([[0.,1.]]),np.ones((1,2)),25)
    res=model(Y,N,25)
    for k in [7,15]:
        assert np.allclose(model(Y,N,k),res,rtol=.001)
    print('100/100',res.round(5))
    for i,(row,dec) in enumerate(zip([[.93,.83,.97],[.85,.74,.92],[74,22,247],[6.4,3.4,11.9],[.09,.04,.20]],[2,2,0,1,2])):
        np.testing.assert_array_equal(np.round(res[i],dec),row)
    for version in ['drop relapse','Swellam 101 controls','Swellam 101 cases','Table 1 sizes']:
        y,n=Y.copy(),N.copy()
        if version=='drop relapse':
            y,n=np.delete(y,1,0),np.delete(n,1,0)
        elif version.startswith('Swellam'):
            j=int(version.endswith('controls'))
            y[5,j]=97
            n[5,j]=101
        else:
            # Scenario only. Omit Papadaki (relapse), Eichelser (two stages
            # with common controls), Huang (discovery and validation sets).
            idx=[0,2,3,4,5,6,8,9,10,11,14,15,16]
            n=np.array([[99,40],[41,32],[36,36],[37,34],[96,86],[80,30],[49,19],
                        [99,21],[106,106],[100,30],[61,10],[103,55],[20,10]],float)
            y=np.floor(Y[idx]*n/100+.5)
            print('rate-preserving weights',model(Y[idx]*n/100,n,25)[:3].round(4))
            print('same subset at 100',model(Y[idx],N[idx],25)[:3].round(4))
        print(version,model(y,n,25)[:3].round(4))
