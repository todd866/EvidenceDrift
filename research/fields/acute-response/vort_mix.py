"""Published aggregate counts. Order is active then placebo, no baseline event then ideation."""
from fractions import Fraction as F
from math import sqrt

# Table 6: baseline n, highest subsequent category none, ideation, behaviour.
arms = [
    [(471,438,32,1),(114,34,80,0),(1,1,0,0)],
    [(387,360,26,1),(57,24,32,1),(0,0,0,0)],
    [(395,370,25,0),(49,18,31,0),(0,0,0,0)],
    [(385,359,26,0),(60,20,40,0),(1,0,1,0)],
    [(1019,920,99,0),(176,72,103,1),(0,0,0,0)],
    [(384,362,22,0),(58,30,28,0),(0,0,0,0)]]
# Table 4 any ideation or behaviour during treatment, assessed n.
for rows,(events,n) in zip(arms,[(113,586),(60,446),(56,445),(67,447),(204,1199),(50,442)],strict=True):
    assert all(total==zero+i+b for total,zero,i,b in rows)
    gap=n-sum(r[0] for r in rows)
    assert 0 <= events-sum(r[2]+r[3] for r in rows) <= gap

def combine(rows):
    return [(sum(a[k][2]+a[k][3] for a in rows),sum(a[k][0] for a in rows)) for k in (0,1)]

vor=combine(arms[:4])+combine([arms[4]])
assert vor==[(111,1638),(184,280),(99,1019),(104,176)]
assert sum(a[0][2] for a in arms[:4])==109
assert sum(a[0][3] for a in arms[:4])==2
assert sum(a[1][3] for a in arms[:4])==1
assert (109-7)+(99-5)+(22-4)==214

def report(name,rows):
    x,y,a,b=[F(*r) for r in rows]
    d,e=x-a,y-b
    mix=lambda p:d*(1-p)+e*p
    se=sqrt(sum(float(q*(1-q)/n) for q,(_,n) in zip((x,y,a,b),rows)))
    print(name, 'pp at 0, 15, 50, 100 percent baseline ideation',
          [round(float(100*mix(F(k,100))),3) for k in (0,15,50,100)])
    print('interaction pp and descriptive Wald interval',*[round(100*(float(e-d)+z*se),2) for z in (0,-1.96,1.96)])
    if d*e<0:
        print('crossing',d/(d-e),float(d/(d-e)))
report('vortioxetine',vor)
report('levomilnacipran',[(112,1010),(264-73,264),(52,593),(150-36,150)])
report('vilazodone',[(80,827),(187-69,187),(64,572),(164-54,164)])
for i in range(4):
    report('vortioxetine dose '+str((i+1)*5),combine([arms[i]])+combine([arms[4]]))

# Table 4 assessed at baseline, minus Table 6 participants with paired scores.
full=[(592-117)+(446-58)+(448-50)+(454-62),116+58+50+61,1219-179,179]
bounds=[]
for (x,n),m in zip(vor,full,strict=True):
    assert n<=m
    bounds.append((F(x,m),F(x+m-n,m)))
print('unpaired', [m-n for (_,n),m in zip(vor,full)])
for k in (0,1):
    a,b,c,d=[pair[k if j<2 else 1-k] for j,pair in enumerate(bounds)]
    lo,hi=a-c,b-d
    assert lo<0<hi
    print('extreme',k,'crossing',float(lo/(lo-hi)), 'pp at 15 and 50',
          [round(float(lo*(100-p)+hi*p),3) for p in (15,50)])
