"""Public ENRICH aggregates only. Optional local PMC XML file as argv[1]."""
from hashlib import sha256
from math import sqrt
from pathlib import Path
import sys
from urllib.request import urlopen
from xml.etree import ElementTree as ET

url='https://pmc-oa-opendata.s3.amazonaws.com/PMC10240623.1/PMC10240623.1.xml'
raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=30).read()
assert sha256(raw).hexdigest()=='cef0c1710d442ee5e8445beb29c199e29b1bcdeb14b0a97ff9c9d49effd97705'
body=' '.join(''.join(ET.fromstring(raw).find('body').itertext()).split())
for phrase in ['163/265','median = 7; SD = 4.0; IQR = 1–14','ranging from 1 to 15',
               'Ninety-one participants (34.3% of the sample) had zero face-to-face contacts post-discharge',
               'minutes, equal to 0 if no contact with peer worker']:
    assert phrase in body,phrase

n=163
tails=n//4
for allowance in (0,.5):
    # Discard all contributions except 40 in each tail, divide by n.
    minimum=sqrt(tails*((7.05-1-allowance)**2+(14-allowance-7.15)**2)/n)
    print('quartile allowance',allowance,'SD lower bound',minimum)
    assert minimum>4.05

# Engaged range implies every engaged participant had positive post-discharge count.
negative=265-n
positive_count=265-91
assert positive_count-n==11
print('No post-discharge meetings among non-engagers',91/negative)
print('Engaged among those meeting post-discharge',n/positive_count)
# Predict engagement using any post-discharge meeting. Descriptive overlap only.
print('Same-window agreement',(n+91)/265)
