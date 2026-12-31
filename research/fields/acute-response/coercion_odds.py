"""Audit Newton-Howes and Stanley Tables 1–2 and a later citation."""
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET

# Table 1, in publication order. Percentages are study summaries.
studies = [[764,49],[11,64],[733,87],[171,22],[99,44],[184,51],[156,33],[282,41],[199,47],[98,47],[222,49],[190,16],[100,48],[50,42],[69,81],[51,69],[91,74],[19,90]]
assert sum(n for n,_ in studies) == 3489
inpatients = studies[:4] + studies[6:]
assert sum(n for n,_ in inpatients) == 3206
print('inpatient papers, USA inpatient papers', len(inpatients), [inpatients[i] for i in (3,4)])
print('No integer count under direct whole-percent rounding:',
      [(n,s) for n,s in studies if not any(-n <= 200*k-2*s*n < n for k in range(n+1))])
odds = F(86,10)
print('ratio of pooled prevalences', F(74,25), 'approx odds ratio', float(F(74*75,26*25)))
print('baseline required for PR > 8:', (odds-8)/(8*(odds-1)))
for p in [F(20,100),F(25,100),F(31,100)]:
    ratio = odds/(1-p+odds*p)
    print('illustrative baseline, implied probability, ratio',float(p),float(p*ratio),float(ratio))
    assert ratio < 5
assert F(745,245) < F(305,100)
url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC4650287.1/PMC4650287.1.xml'
raw = urlopen(url, timeout=25).read()
assert sha256(raw).hexdigest() == 'fca18976017cb30ec1c577c6f0f90116280e45816f06cfc463e211b3e9e75e87'
root = ET.fromstring(raw)
links = [x.attrib['rid'] for p in root.iter('p')
         if 'more than eight times as likely' in ''.join(p.itertext())
         for x in list(p.iter('xref'))[:1] if x.text == '10']
assert len(links) == 1
ref = root.find(".//ref[@id='%s']" % links[0])
assert '10.1192/pb.bp.111.037358' in ''.join(ref.itertext())
print('verified citation',links)
