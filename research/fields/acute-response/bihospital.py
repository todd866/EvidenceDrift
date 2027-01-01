"""Bi et al., Tables S3-S6, Ge Figure 3A and Sun Figure 3. Aggregate only."""
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from ssripool import fit, sun, show


def source(path, pin):
    with urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC'+path,timeout=60) as r:
        data = r.read()
    assert sha256(data).hexdigest() == pin, path
    return data


def body(pmc, pin):
    root = ET.fromstring(source(f'{pmc}.1/PMC{pmc}.1.xml',pin))
    return ' '.join(''.join(root.find('body').itertext()).split())


bi = body(8856626,'06fbb561a5ed4e15546ebce23d424178668bafff1c06055a7646fc37554010f0')
ge = body(11582889,'c3826b32d0dcedbd4a97fdf8231585a621ed125a591e13dbb31d65e9186f2bc8')
assert 'patients who died in the hospital' in bi
assert 'day the patient died in a hospital' in bi
assert 'hazard ratio of 0.33' in bi and 'was 0.42' in bi
assert 'only included patients under 65 years of age' in ge
source('8856626.1/NIHMS1753649-supplement-3.pdf',
       'ca6436e3b88941efb2773a8a63ef9534df91cb5c9003c9b04fab0cf9126e1ff9')
source('11582889.1/vdae181_fig3.jpg',
       'bfd3a89896ffa65349911bed4f15af6f6c7bdeed148c5c125652da3200533574')
source('12224260.1/vdaf075_fig3.jpg',
       '7406a9444aaccf6c757209112cfc881f2fa72ef28b68b56642f1420cbe98d50d')
# S3 and S4 transcribed counts. A person can appear in at most three drug columns.
assert 182+56 == 238 and 10+20 == 30
extra = 10+13+38-56
print('possible multi-drug user counts',[(extra-2*t)+t for t in range(extra//2+1)])
# GBM only. Figure 3 of Sun repeats these six rows of Figure 2.
s = [sun[i] for i in (0,3,7,8,9,10)]
g = [('Bi',-1.1087,.4887),('Caudill',-.4308,.2147),
     ('Edstrom',1.2,.1074),('Otto',.2311,.1314)]
for rows,method,expected in [(g,'DL',1.05),(s,'REML',1.09)]:
    full = fit(rows,method)
    assert abs(full[0]-expected)<.01
    show(method+' as plotted',full)
    rest = [r for r in rows if r[0]!='Bi']
    show(method+' excluding Bi',fit(rest,method))
    for name,row in [('matched',g[0]),('full',s[3])]:
        show(method+' fluoxetine only '+name,fit(rest+[row],method))
