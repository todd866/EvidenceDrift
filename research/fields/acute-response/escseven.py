"""Yin Figure 3, S6 and S11. Uses pinned downloads and PDF checks from esctea."""
from contextlib import redirect_stdout
from io import StringIO
from xml.etree import ElementTree as ET

with redirect_stdout(StringIO()):
    from esctea import raw, pin, page, c, u, row, fixed, pool, short, new

fig='12888_2023_5382_Fig3_HTML.jpg'
pin(fig,'PMC10675869.1/'+fig,'348ebf01bae4d269aebdfed0ae599d75b9d5a97c3dc10f022beb7fa373aafdcc')
xml=ET.fromstring(raw)
assert 'less than 7 on the 17-item HAM-D' in ''.join(xml.itertext())
assert row[8:10]==['80.0%/83.2%','54.4%/60.9%']
assert 'Full Analysis Set (FAS) n (%) 162 (98.8) 160 (100.0)' in page(c,5)
for s in ['HAM-D total score ≤ 7','60.9% versus 54.4%', '83.2%, and 80.0%']:
    assert s in page(c,9)
assert '62.9% and 68.4%' in page(u,9)
assert '1-week double-blind tapering period' in page(u,3)
assert 'Full Analysis Set (FAS) n (%) 143 (99.3) 139 (97.2)' in page(u,6)

# Manual plot readings in order, failures and totals, escitalopram first.
names=['926','927','SCT35','Khan','Nierenberg','Wade','Bielski','Montgomery']
response=[(67,149,57,138),(48,138,59,141),(82,138,87,138),(48,140,75,138),
          (165,274,160,273),(63,144,77,151),(44,101,54,101),(35,148,32,145),
          (33,164,27,160),(45,143,54,144),(81,299,107,296)]
remission=[(93,149,79,138),(73,138,87,141),(103,138,104,138),(80,140,90,138),
           (189,274,176,273),(85,144,99,151),(61,101,65,101),(46,148,46,145),
           (155,299,185,296),(75,164,63,160)]
def audit(data,labels,totals,q):
    assert list(map(sum,zip(*data)))==totals
    rows=[(k,*v) for k,v in zip(labels,data,strict=True)]
    assert round(pool(rows)[4],2)==q
    print('printed',short(fixed(rows),5))
    return rows
r=audit(response,names+['C','U','Soares'],[711,1838,789,1825],17.55)
m=audit(remission,names+['Soares','C'],[960,1695,994,1681],14.09)

def nearest(n,tenths):
    return (n*tenths+500)//1000
def compatible(n,tenths):
    return [x for x in range(n+1) if abs(2000*x-2*n*tenths)<=n]
for (_,a,n,b,j),t,v in [(r[8],200,168),(m[-1],456,391),(new[9],390,306)]:
    assert (nearest(n,t),nearest(j,v))==(a,b)
assert nearest(144,371)==53 and r[9][3]==54
assert not compatible(143,390)
assert compatible(141,390)==[55]
assert not compatible(162,609) and not compatible(162,832)
assert compatible(161,609)==[98] and compatible(161,832)==[134]
assert compatible(160,544)==[87] and compatible(160,800)==[128]
assert not compatible(139,684) and compatible(143,629)==[90]
print('conditional response',short(fixed(r[:8]+[('C',32,160,27,161)]+r[9:]),5))
# x and y are numbers scoring exactly seven. Hold all other studies fixed.
def scenario(x,y):
    trial=('C',73+x,160,63+y,161)
    return fixed([trial]),fixed(m[:-1]+[trial])
print('conditional remission',scenario(0,0))
print('first direction reversal',next(y for y in range(99) if scenario(0,y)[0][0]<1))
print('first pooled upper bound below one',next((y for y in range(99) if scenario(0,y)[1][2]<1),None))
print('first pooled direction reversal',next((x for x in range(88) if scenario(x,0)[1][0]>1),None))
for x in [0,5,10,15,20]:
    y=next(i for i in range(99) if scenario(x,i)[0][0]<1)
    z=next(i for i in range(99) if scenario(x,i)[1][2]<1)
    print(x,y,z,short(scenario(x,z)[1],6))
print('compatible shared denominators', [n for n in range(1,163) if compatible(n,609) and compatible(n,832)])
assert [n for n in range(1,163) if compatible(n,609) and compatible(n,832)]==[161]
print("esc denominators",[n for n in range(1,161) if compatible(n,544) and compatible(n,800)])
for x,y in [(10,10),(10,20),(10,21),(10,24),(10,25),(25,10)]:
    print(x,y,[short(vals,6) for vals in scenario(x,y)])
