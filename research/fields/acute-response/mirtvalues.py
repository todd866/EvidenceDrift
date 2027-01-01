"""Check PIVOT source coverage and trial rows. Python, pymupdf, openpyxl."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys
from urllib.request import urlopen
from xml.etree import ElementTree
import pymupdf
from openpyxl import load_workbook

def fetch(name, cache, digest):
    url = 'https://pmc-oa-opendata.s3.amazonaws.com/' + name
    data = (Path(sys.argv[1])/cache).read_bytes() if sys.argv[1:] else urlopen(url, timeout=45).read()
    assert sha256(data).hexdigest() == digest
    return data

article = fetch('PMC7434060.1/PMC7434060.1.xml','PMC7434060.1',
                'd95895155f21219b09d134faa1586c69b5aa4eb27ab4eff36d7fbcf03724fa3e')
body = ' '.join(' '.join(ElementTree.fromstring(article).find('body').itertext()).split())
assert all(s in body for s in ['454/501','378/501','46/501','N=525','3400'])
form = fetch('PMC7434060.1/jopm_v11i2e11167_app1.pdf','pivot.pdf',
             '4b4a2047010055037a28714b8193706b3a2b36bccd65ab8a9a8ea27cb1193463')
with pymupdf.open(stream=form,filetype='pdf') as pdf:
    text = ' '.join(' '.join(p.get_text() for p in pdf).split()).lower()
assert re.findall(r'section (\d+):', text) == list('12345679')
assert 'ability to work? please choose up to 3' in text
assert 'please select all that apply' in text
for phrase in ['very important','somewhat important','think more clearly','main priority']:
    assert phrase not in text
print(text[text.index('section 7:'):text.index('section 9:')])
# Figure counts manually transcribed from Appendix 2, supplementary figure 1.
fetch('PMC7434060.1/jopm_v11i2e11167_app2.pdf','pivot2.pdf',
      '079ed8988208ca124833f3f8c77906c390f9590d94927a8e055776d72473d556')
print('minimum concentration without depressed mood', max(0,180-111), 'of',511)
for n in [501,525]:
    print('universe',n,'both very important',max(0,454+378-n),'to',min(454,378))
    print('cognitive very important without recorded first choice',378-46,'to',min(378,n-46))
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx'
b=(Path(sys.argv[1])/'mhmmc1.xlsx').read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
assert sha256(b).hexdigest()=='e75a8891d266ea671cba33b7029377c2927fb96db2c030600d6607c1e5d6e5b0'
sheets=[list(w.values)[1:] for w in load_workbook(BytesIO(b),read_only=True,data_only=True)]
rows = {r[1]:r for r in sheets[0] if r[0]=='SSRI' and r[4]==42}
assert set(rows)=={f'HDRS-{i}' for i in range(1,18)}|{'HDRS-17-sum','HDRS-6-sum'}
for item in ['HDRS-17-sum','HDRS-1','HDRS-8']:
    assert rows[item][3]=='MRZ'
    print(item,rows[item][-8])
