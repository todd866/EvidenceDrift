"""Read ADOPT PGx Table 3 and bound observed paired remission, no imputation."""
import hashlib, sys
from pathlib import Path
from fractions import Fraction as F
from xml.etree import ElementTree as ET

data = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest() == 'b8769dd7727b65b2c44fdc626d90dcf31c0cc54984315bfdfa8777425df95cd7'
root = ET.fromstring(data)
def text(x):
    return ' '.join(''.join(x.itertext()).split())
assert '351 [50.7%] in the genotype-guided group and 341 [49.3%]' in text(root)
rows = [[text(c) for c in tr] for tr in root.iter('tr')]
def get(prefix):
    row, = [r for r in rows if r[0].startswith(prefix)]
    return [tuple(map(int,c.split()[0].split('/'))) for c in row[1:3]]
groups = list(zip((351,341),get('PROMIS score remission'),get('PHQ-8 remission')))
assert groups == [(351,(153,317),(95,318)),(341,(122,310),(65,309))]

# u observed on both. a,b positives on each within u. k positive on both.
# For these margins k=0 is feasible even if all positives are paired.
def configs(n,p,q):
    (x,s),(y,t)=p,q
    for u in range(s+t-n,min(s,t)+1):
        assert x+y<=u
        for k in range(min(x,y)+1):
            a,b=max(k,x-s+u),max(k,y-t+u)
            cells=(k,a-k,b-k,u-a-b+k,x-a,s-u-x+a,y-b,t-u-y+b,n-s-t+u)
            assert min(cells)>=0 and sum(cells)==n
            yield F(k,u),F(a+b-2*k,u),cells

g,c=[list(configs(*group)) for group in groups]
for arm in g,c:
    print('joint min/max, minimum discordance count, fraction',
          min(arm)[0],max(arm)[0],min(z[1]+z[2] for _,_,z in arm),min(d for _,d,_ in arm))
print('joint RD bounds',float(min(g)[0]-max(c)[0]),float(max(g)[0]-min(c)[0]))
max_c=max(c)[0]
print('minimum guided discordance to erase advantage',
      min((d,j,z) for j,d,z in g if j<=max_c), 'control',max(c))
paired_max = [max(j for j,d,z in arm if sum(z[:4])==u) for arm,u in zip((g,c),(317,309))]
print('maximum overlap, minimum guided discordance at reversal',
      min((d,j,z) for j,d,z in g if sum(z[:4])==317 and j<=paired_max[1]))

# For every feasible number missing both, construct a pair of tables
# attaining the lower bound among paired PROMIS remitters.
def best_by_missing(arm):
    out={}
    for _,_,z in arm:
        both,only_a,only_b,neither,*rest=z
        m=z[-1]
        out[m]=min(out.get(m,(F(2),())),(F(only_a,both+only_a),z))
    return out

left,right=map(best_by_missing,(g,c))
bound={}
for i,(_,a) in left.items():
    for j,(_,b) in right.items():
        den=a[0]+a[1]+b[0]+b[1]
        num=a[1]+b[1]
        assert den==210+i+j and num==50+i+j
        bound[i+j]=F(num,den)
assert set(bound)==set(range(65))
for m in [0,32,64]:
    print('missing both',m,'minimum fraction',bound[m],float(bound[m]))

# Table 1 and time-trend prose, same baseline group, sample SD convention.
assert ['Depression','61.5 (8.2)','61.6 (8.6)','61.5 (7.9)'] in rows
assert '61.6 (8.6) vs 61.5 (7.0) at baseline' in text(root)
def pooled_sd(g,c,gap):
    return ((350*g*g+340*c*c+351*341/692*gap**2)/691)**.5
# Give each rounded mean and SD half a final digit in either direction.
assert pooled_sd(8.65,7.05,.2)<8.15
assert 8.15<pooled_sd(8.57,7.87,.1)<8.25
print('maximum pooled SD using prose',pooled_sd(8.65,7.05,.2))
