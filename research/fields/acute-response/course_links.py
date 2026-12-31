"""Inputs: Dutch module HTML, OSF gtezd PDF. Output contains no names."""
import re, html, hashlib, sys, subprocess
from pathlib import Path

def clean(s):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ',s)).split())

def key(s):
    name = re.split(r' et al| & | \(',s)[0]
    return re.sub('[^a-z0-9]','',name.lower())+re.search(r'\d{4}',s)[0]

def digest(x):
    return hashlib.sha256(x).hexdigest()

tables = re.findall(r'<table\b.*?</table>',Path(sys.argv[1]).read_text(),re.S)
pins = ['fdbd262e6cd734ef664f44a8bb0d8446454045884bb8e816a3ff2b89edf70b0f',
        '55b2aad164f99f661572f40998715ed3deb25e6a0be95cf954ba1c3a7f72a735']
assert [digest(clean(t).encode()) for t in tables[8:10]] == pins
a,b = [{key(clean(x)) for x in re.findall('<td.*?</td>',t,re.S) if clean(x)}
       for t in tables[8:10]]
assert (len(a),len(b),len(a&b)) == (101,80,15)
assert digest(Path(sys.argv[2]).read_bytes()) == '42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba'
text = subprocess.check_output(['pdftotext','-layout',sys.argv[2],'-'], text=True)
groups = text.split('C.1 List of included studies')[-1].split('C.2')[0].split('⚫')[1:]
assert len(groups)==80
links = set()
for group in groups:
    tag = re.sub('[^a-z0-9]','',group.splitlines()[0].lower())
    for ref in re.split(r'\n\s*o\s+',group)[1:]:
        year = re.search(r'\((\d{4})',ref)
        if not year:
            continue
        token = re.sub('[^a-z0-9]','',ref.split()[0].lower())+year[1]
        if token in a-b and tag in b-a:
            links.add((token,tag))
assert len(links)==len({x for x,y in links})==len({y for x,y in links})==9
print('direct, extra, total candidates',len(a&b),len(links),len(a&b)+len(links))
d = text.split('D. Characteristics of included studies')[-1].split('E. Classification of interventions')[0]
arms = [int(x) for x in re.findall(r'\sSUP->nat\s.*?DSM-\S+\s+(\d+)',d)]
assert arms==[87,154,60]
print('SUP->nat randomized counts',arms,sum(arms))
