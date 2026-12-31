"""Follow two review estimates into the original expenditure tables."""
import csv
import hashlib
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from scipy.stats import pearsonr
from art_cost_units import load

PDF = {
    3: ('1493/1287','b29ec51066ed15f1030b926730f3a229ae6c87b3b91e4ec496063a78c320f148'),
    12: ('671/518','c7e99248a1f627dc7b54a20a7a274c0cbc5f4150bfe389cdbead414ef0f7eb84'),
}


def source(root, study):
    suffix, digest = PDF[study]
    path = root/f'shan{study}.pdf'
    url = 'https://www.shanlaxjournals.in/journals/index.php/economics/article/download/'+suffix
    raw = path.read_bytes() if path.exists() else urllib.request.urlopen(url,timeout=60).read()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError('publisher version changed')
    if not path.exists():
        path.write_bytes(raw)
    return ' '.join(subprocess.check_output(['pdftotext','-layout',str(path),'-'],text=True).split())


def verify(root):
    data = load(root)
    with ZipFile(root/'hoad007.docx') as z:
        doc = ET.fromstring(z.read('word/document.xml'))
    for node in doc.iter():
        node.tag = node.tag.split('}')[-1]
    rows = [[''.join(x.text or '' for x in cell.iter('t')).strip()
             for cell in row.findall('tc')] for row in list(doc.iter('tbl'))[2].findall('tr')]
    for no,terms in [(12,['1,44,184','1,35,026','95,590','1,03,521','3,82,731','$18,592.63']),
                     (3,['2,38,000','$12,618.84']),(25,['€2000','€6000','4000'])]:
        row, = [r for r in rows if r[0]==str(no)]
        if not all(v in ' '.join(row) for v in terms):
            raise ValueError('supplementary extraction mismatch')
    text = source(root,12)
    for n,v in AGE+SOCIAL+[(489,144393)]:
        if f'{n} {v}' not in text:
            raise ValueError('2018 table changed')
    if not re.search(r'95,590',text) or 'Total 74 21 4 1 100' not in source(root,3):
        raise ValueError('source values changed')
    return data


AGE = [(103,88206),(179,129569),(104,164988),(103,205549)]
SOCIAL = [(40,95490),(78,135026),(315,144184),(56,103521)]


def weighted(groups):
    return sum(n*x for n,x in groups)/sum(n for n,_ in groups)


def scenario(data, scale12=1, scale3=1, bangladesh=True):
    rows = []
    for c,r,x,cost,gdp,*_ in data:
        if not bangladesh and c=='Bangladesh':
            continue
        scale = {( 'India',2794):scale12, ('India',2309):scale3}.get((c,x),1)
        if scale is not None:
            rows.append((c,x/10*scale,cost*scale,gdp))
    asia = [x for c,x,_,_ in rows if c in ('India','Vietnam','Bangladesh')]
    corr,p = pearsonr([r[2] for r in rows],[r[3] for r in rows])
    return [len(rows),round(max(r[2] for r in rows),1),sum(r[1]>100 for r in rows),
            len(asia),round(sum(asia)/len(asia),3),round(float(corr),5),round(float(p),5)]


def main(root):
    data = verify(root)
    if sorted(x for c,r,x,*_ in data if c=='India') != [516,1801,2309,2794]:
        raise ValueError('check SIV match')
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('scenario rows max_ppp above_gdp asia_rows asia_mean r nominal_p'.split())
    for label,args in [('printed',()),('total_2018',(144393/382731,)),
                       ('social_2018',(weighted(SOCIAL)/382731,)),
                       ('omit_2018',(None,)),('omit_two_India',(None,None)),
                       ('omit_three',(None,None,False)),
                       ('total_and_midpoints',(144393/382731,164000/238000))]:
        w.writerow([label,*scenario(data,*args)])


if __name__=='__main__':
    main(Path(sys.argv[1]))
