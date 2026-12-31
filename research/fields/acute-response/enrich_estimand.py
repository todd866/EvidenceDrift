"""Source checks and synthetic principal strata. No patient reconstruction."""
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET

def source(pmc, name, digest):
    url = f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/{name}'
    raw = urlopen(url,timeout=30).read()
    assert sha256(raw).hexdigest()==digest
    if name.endswith('.xml'):
        return ' '.join(''.join(ET.fromstring(raw).find('body').itertext()).split())

protocol=source(7478470,'PMC7478470.1.xml','4146d7139bd182126111a3be6af5b41480fa8b607f5d8c0318432fe90107b0d3')
assert 'at least two peer worker meeting' in protocol and 'complier average causal effect' in protocol
trial=source(8776565,'PMC8776565.1.xml','e189ec36ffca0210afa10bc85f826ec3600a408adba2445dcf242cd4dac4ac2e')
assert 'RR 0·88 [0·76–0·99]' in trial and '163 (62%) of 265' in trial
# Table 4 manually transcribed from this pinned appendix.
source(8776565,'mmc1.pdf','24d9fde7988611c78600e703f3a244749d8f52fb319bbac826a45458fa1042ba')

# Hypothetical one-sided uptake. Under offer with receipt set to zero
# both strata have risk 55%. Under natural uptake C has risk 44%.
c,n=16300,10200
off_c,off_n=7172,5610
no_receipt=8965+off_n
for ctrl_c in [8150,6520]:
    ctrl_n=13250-ctrl_c
    assert 0<=ctrl_c<=c and 0<=ctrl_n<=n
    indirect=F(off_c+off_n,no_receipt)
    direct=F(no_receipt,ctrl_c+ctrl_n)
    total=F(off_c+off_n,ctrl_c+ctrl_n)
    assert indirect*direct==total
    assert [round(float(x),2) for x in (indirect,direct,total)]==[.88,1.10,.96]
    print('synthetic C and N control events',ctrl_c,ctrl_n,'indirect, direct, total, C assignment RR, C receipt RR',
          *(round(float(x),5) for x in (indirect,direct,total,F(off_c,ctrl_c),F(off_c,8965))))
