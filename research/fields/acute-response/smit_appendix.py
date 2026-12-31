"""Compare all reported Appendix I cells with pinned aggregate data."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from zipfile import ZipFile

with redirect_stdout(StringIO()):
    from smit import rows, ids, fit

url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC10476060.1/S0033291722002422sup001.docx'
raw = Path(sys.argv[2]).read_bytes() if len(sys.argv)>2 else urlopen(url, timeout=30).read()
assert sha256(raw).hexdigest() == '1648b8869f2bbba343ba544a4bef8290928766c3dc0945becb26bf808e917bc1'
with ZipFile(BytesIO(raw)) as z:
    root = ET.fromstring(z.read('word/document.xml'))
table = [[''.join(x.text or '' for x in c.findall('.//{*}t')).strip()
          for c in rr.findall('./{*}tc')]
         for rr in root.findall('.//{*}tbl')[-1].findall('./{*}tr')]
groups = [
    (3,'disorder',['depression','SMI']),
    (6,'diagnosis_inclusion',['cut-off','diagnosis']),
    (9,'recruitment',['Clinical','nonclinical_or_mixed']),
    (12,'delivery2',['In distance','In person','Mixed']),
    (16,'format',['Group','Individual']),
    (19,'condition_arm2',['CAU','Other','WL']),
    (23,'specific_group',['Yes','No']),
    (26,'perinatal',['Yes','No']),
    (29,'structure_intervention',['Structured','Unstructured']),
]
observed, fitted = {}, {}
for start, field, labels in groups:
    for j,label in enumerate(labels,start):
        for cat,col in zip('CPF',(2,6,10)):
            if table[j][col]=='NA':
                continue
            keys = [i for i in ids(cat) if (rows[i][field]!='Clinical'
                    if label=='nonclinical_or_mixed' else rows[i][field]==label)]
            key = (field,label,cat)
            observed[key] = (int(table[j][col]), *map(float,re.findall(r'-?\d+\.\d+',table[j][col+1])))
            assert len(observed[key])==4
            fitted[key] = (len(keys), *(round(x,2) for x in fit(keys,critical=1.95996398454)[:3]))
            if observed[key]!=fitted[key]:
                print(key,observed[key],fitted[key])
print(len(observed),sum(observed[k]==fitted[k] for k in observed))
assert len(observed)==55
assert sum(observed[k]==fitted[k] for k in observed)==45
assert sum(observed[k][:2]==fitted[k][:2] for k in observed)==51
smi = ('disorder','SMI','F')
assert observed[smi]==fitted[smi]==(18,0.08,-0.02,0.19)
print('SMI functional', observed[smi])
for a,b in [('Yes','No'),('No','Yes')]:
    assert observed['perinatal',a,'F'][:2]==fitted['perinatal',b,'F'][:2]
    assert observed['perinatal',a,'C']==fitted['perinatal',a,'C']
