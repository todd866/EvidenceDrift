"""Independent table reading on the worker. Send only published aggregate tables."""
import hashlib, json, subprocess, tempfile, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

def tables(folder):
    with zipfile.ZipFile(folder/'sup.docx') as z:
        doc=ET.fromstring(z.read('word/document.xml'))
    for t in doc.findall('.//{*}tbl')[:2]:
        yield [[''.join(c.itertext()) for c in row.findall('./{*}tc')] for row in t.findall('./{*}tr')]
    t=list(ET.parse(folder/'panda.xml').iter('table-wrap'))[3]
    yield [[''.join(c.itertext()) for c in row] for row in t.iter('tr')]

def prompt(folder):
    return """Audit published tables only. No tools. In S1 and S2 compute negative evaluations overall, and among improved and worsened. Also compute the fraction of negative evaluations whose repeated rating worsened. State why these are not accuracy or causal estimates. In the separate UK trial groups of 324 and 329, compute the minimum number in each arm who could simultaneously meet PHQ remission and fail Beck remission at week 6 using only published margins allowing different missing sets. Give counts and explain. Under 250 words. """+json.dumps(list(tables(folder)),ensure_ascii=False)

if __name__=='__main__':
    s=prompt(Path(sys.argv[1]))
    print(hashlib.sha256(s.encode()).hexdigest(),flush=True)
    if sys.argv[2:]==['read']:
        with tempfile.TemporaryDirectory() as tmp:
            print(subprocess.run([str(Path.home()/'.local/bin/agy'),'--disable-slash-commands','--model','gemini-4-neon-high','-p',s],cwd=tmp,check=True,timeout=510,capture_output=True,text=True).stdout)
