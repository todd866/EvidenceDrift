"""eTable 3 inputs transcribed from page 8. Adjusted days per baseline patient."""
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as E
from decimal import Decimal as D
import sys
root=Path(sys.argv[1])
def source(name,digest):
    raw=(root/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw
source('qsup.pdf','4c765c8af0f9c0b49dd6f5595b72ffae23951ab61c23be76eddbb040748ad0a7')
follow=E.fromstring(source('PMC11046341.xml','f6b3bb7772512f30c208a6cadcba5890b4075f498c0e4bc6554dd8104ad57a80'))
def text(e):return ' '.join(''.join(e.itertext()).split())
for row in list(follow.iter('table-wrap'))[2].iter('tr'):
    if text(row).startswith(('Cognitive function scale','Agitated or reactive')):
        print([text(x) for x in row])
def effects(row):
    total,baseline,other,psych=map(D,row.split())
    print('sum, all, residual, source offset %, observed attenuation %',
          baseline+other+psych,total,total-baseline-other-psych,
          round(-100*(other+psych)/baseline,2),round(100*(1-total/baseline),2))
effects('-9.43 -9.38 -0.12 0.02')
effects('-4.46 -7.18 0.94 1.92')
# Unknown covariance between the two psychiatrist estimates.
for rho in (-1,0,1):
    se=(.84**2+.37**2-2*rho*.84*.37)**.5
    print('rho, normal interval for psych difference',rho,1.90-1.96*se,1.90+1.96*se)
