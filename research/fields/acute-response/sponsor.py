from pathlib import Path
from hashlib import sha256
import sys
from urllib.request import urlopen
from xml.etree import ElementTree
from check import data

raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(
    'https://pmc-oa-opendata.s3.amazonaws.com/PMC4158430.1/PMC4158430.1.xml',timeout=30).read()
assert sha256(raw).hexdigest()=='9d00291b931bc27dbc422f88daf3ec52bb729c5706a28eea50f38cf79ac3c4b7'
s=' '.join(ElementTree.fromstring(raw).itertext())
labels="""Leinonen 1999,Amini 2005,Hong 2003,Versiani 2005,Wheatley 1998,Winokur 2003,Benkert 2000,Schatzberg 2002,Wade 2003,Behnke 2003,Thase 2000,Schoemaker 2002""".split(',')
high=[]
for label,row in zip(labels,data,strict=True):
    assert s.count(label+' Methods ')==1
    block=s.split(label+' Methods ')[1].split(' Methods ')[0]
    flag=block.split('Free of Sponsorship bias? ')[1]
    if flag.startswith('High risk The funding source is the pharmaceutical company of mirtazapine'):
        high.append(sum(row[:2]))
    else:
        assert flag.startswith('Unclear risk The funding source is not described.')
print("high risk trials, participants",len(high),sum(high))
assert (len(high),sum(high))==(11,2590)
