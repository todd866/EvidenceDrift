"""Public Zenodo trial. Python, curl, pandas, pyreadstat. Aggregate output only."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
import pyreadstat

with TemporaryDirectory() as tmp:
    path=Path(sys.argv[1] if sys.argv[1:] else tmp)/'boulder.sav'
    if not sys.argv[1:]:
        path.write_bytes(check_output(['curl','-fsSL','--max-time','60',
            'https://zenodo.org/api/records/5645184/files/Repository_BPT%20CBT_Rohdaten.sav/content']))
    assert sha256(path.read_bytes()).hexdigest()=='219b8b8ba55f6ec3a687d644f5ce262bd5699efa6cd178e20525d6a8c99aaad7'
    d,m=pyreadstat.read_sav(str(path))
assert m.variable_value_labels['Gruppe_t0t1']=={1:'BPT',2:'CBT'}
import numpy as np

def madrs(t):
    return d[[f't{t}sigma_{i}' for i in range(1,11)]].to_numpy().sum(1)

arm=d.Gruppe_t0t1.to_numpy()
post=madrs(0)-madrs(1)
late=madrs(0)-madrs(4)
assert np.isfinite(post).sum()==140 and np.isfinite(late).sum()==123

def summary(y):
    z=y[np.isfinite(y)]
    return len(z),z.mean(),z.var(ddof=1)/len(z)

for y in (post,late):
    b,c=[summary(y[arm==i]) for i in (1,2)]
    diff=b[1]-c[1]
    se=np.sqrt(b[2]+c[2])
    print('n, mean gain, variance of mean',b,c,'difference, SE, lower',diff,se,diff-1.96*se)
# Follow-up minus comparator plus early comparator minus exercise.
# Overlap correction for the two CBT sample means under independent subjects.
x,y=post[arm==2],late[arm==2]
both=np.isfinite(x+y)
n,m,v=summary(x)
cov=np.cov(x[both],y[both])[0,1]*both.sum()/(n*c[0])
# Published exercise ITT gain 3.00, SD 8.97, n=77. Treat imputed values as fixed.
epvar=8.97**2/77
joint=diff+m-3.00
jointse=np.sqrt(se**2+v+epvar-2*cov)
print('CBT overlap, covariance, EP variance',both.sum(),cov,epvar)
print('joint contrast, SE, lower',joint,jointse,joint-1.96*jointse)
# Published contrast SEs, no use of Bonferroni-adjusted within-arm intervals.
vsum=1.65**2+9.17**2/77+epvar
print('break-even covariance',(vsum-((.67+2.99)/1.96)**2)/2)
for assumed in (0,cov,.8):
    print('covariance, lower',assumed,.67+2.99-1.96*np.sqrt(vsum-2*assumed))
# Equal opposing shifts to the two sets of imputed gains, published CI width fixed.
print('tipping shift',(3-2.58)/((79-b[0])/79+(77-c[0])/77))
assert (b[0],c[0],both.sum())==(68,55,53)
assert diff-1.96*se > -3 and -.1 < joint-1.96*jointse < 0
