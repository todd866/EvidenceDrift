"""Manual Figure 2 and 3 transcription in Figure 2 order. See HUNDRED.md."""
import sys,hashlib,xml.etree.ElementTree as E
for path,pin in zip(sys.argv[1:],[
'22a98894d00ace230a18d8b0ff29787909709694ef22795c871990424a78c89f',
'1732a5d8c35076960a0123177680721914ed44a24ee4f74b5b4a17856aec548b',
'415bcc6ac38046f90881805b36139cd1eaeb2f8b6bdfb6b94a25a534d0940a89',
'2a1bf56ea64c7f5c32f4d31780a7cb97e2ee1a5bfcc96188e1ffd4bb8f34ef6d'],strict=True):
    with open(path,"rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==pin
def table(file,i):
    return ' '.join(' '.join(E.parse(file).findall('.//table-wrap')[i-1].itertext()).split())
assert '56.5' in table(sys.argv[1],1) and '69.1' in table(sys.argv[1],1)
assert '140 94 (67.2) 46 (32.8)' in table(sys.argv[2],1)
assert 'miR-155 0.405 56.5 69.1' in table(sys.argv[2],3)
import numpy as np

from scipy.stats import binomtest
s=[(87,79,93),(57,47,67),(78,69,86),(78,69,86),(100,96,100),(96,90,99),(95,89,98),(83,74,90),(100,96,100),(100,96,100),(66,56,75),(94,87,98),(85,76,91),(71,61,80),(94,87,98),(65,55,74),(100,96,100)]
c=[(90,82,95),(69,59,78),(75,65,83),(89,81,94),(74,64,82),(96,90,99),(97,91,99),(80,71,87),(60,50,70),(51,41,61),(69,59,78),(100,96,100),(70,60,79),(43,33,53),(100,96,100),(82,73,89),(90,82,95)]

from scipy.stats import norm
def fit(a,b,n,m):
    cells=np.array([a,n-a,b,m-b],float)
    if not cells.min():cells+=.5
    y=np.log(cells)@[1,-1,1,-1]
    v=(1/cells).sum()
    return y,v
def interval(y,v):
    return np.exp(y+np.array([-1,0,1])*norm.ppf(.975)*np.sqrt(v))
def pool(pairs):
    y,v=np.array(pairs).T
    w=1/v
    q=w@((y-np.average(y,weights=w))**2)
    tau=max(0,(q-len(y)+1)/(w.sum()-w@w/w.sum()))
    w=1/(v+tau)
    return interval(np.average(y,weights=w),1/w.sum()),100*(q-len(y)+1)/q,w*100/w.sum()
pairs=[fit(x[0],y[0],100,100) for x,y in zip(s,c)]



def ci(k,n):
    return tuple(round(100*x) for x in binomtest(k,n).proportion_ci())
for est,lo,hi in s+c:
    assert ci(est,100)==(lo,hi)
print('common denominator matches',len(s+c))
for k,n in [(20,20),(9,10),(10,10),(37,37),(97,101)]:
    print(k,n,ci(k,n))
# Figure 3 values in reverse display order, columns low, DOR, high
fig=np.array([(25.10,60.23,144.56),(1.65,2.95,5.27),(5.53,10.64,20.47),
(13.08,28.69,62.89),(33.89,565.08,9421.92),(141.48,582,2394.21),
(142.81,614.33,2642.77),(9.55,19.53,39.95),(18.13,300.26,4972.55),
(12.64,209.12,3459.44),(2.39,4.32,7.81),(162.39,2922.23,52586.84),
(6.59,13.22,26.52),(1.03,1.85,3.32),(162.39,2922.23,52586.84),
(4.39,8.46,16.29),(100.09,1732.43,29986.33)])
pred=np.array([interval(*p) for p in pairs]).round(2)
assert np.flatnonzero((pred!=fig).any(axis=1)).tolist()==[5]
print("Swellam 2019 using 96 and 96",pred[5])
# One compatible alternative, not a unique solution. Swapping arms gives the same DOR.
pairs[5]=fit(96,97,100,101)
assert ci(97,101)==(90,99)
assert np.array_equal(interval(*pairs[5]).round(2),fig[5])
weights=np.array([4.13,7.02,4.08,7.08,6.99,4.08,7.07,4.19,4.18,6.97,6.08,6.14,4.18,6.90,7.02,7.08,6.81])[::-1]
assert np.isclose(weights.sum(),100)
for keep in (np.arange(17),np.delete(np.arange(17),1)):
    print("printed weights",np.exp(np.average(np.log(fig[keep,1]),weights=weights[keep])))
    print("DL diagnostic check",pool([pairs[i] for i in keep])[:2])
print("Zhao nominal margins",interval(*fit(20,9,20,10)))
print("Mar-Aguilar assuming 58/61",interval(*fit(58,10,61,10)))
