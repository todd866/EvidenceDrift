"""Audit two Mendeley versions and HMAT summaries. Python, openpyxl and pypdf."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
from subprocess import check_output
import sys
from zipfile import ZipFile

from openpyxl import load_workbook
from pypdf import PdfReader

def fetch(url, local):
    if len(sys.argv)==2:
        return (Path(sys.argv[1])/local).read_bytes()
    return check_output(['curl','-fsSL','--max-time','60',url])

api='https://data.mendeley.com/public-api/'
digest='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
for v in (1,2):
    meta=json.loads(fetch(api+f'datasets/83rthbp8ys/files?folder_id=root&version={v}',f'v{v}.json'))
    hit,=[r for r in meta if r['filename'].endswith('.xlsx')]
    assert hit['content_details']['sha256_hash']==digest
    with ZipFile(BytesIO(fetch(api+f'zip/83rthbp8ys/download/{v}',f'v{v}.zip'))) as archive:
        name,=[n for n in archive.namelist() if n.endswith('.xlsx')]
        buf=archive.read(name)
        assert sha256(buf).hexdigest()==digest
    print('version',v,hit['id'],len(buf),digest)

raw=list(load_workbook(BytesIO(buf),read_only=True,data_only=True)['DATA'].values)
assert raw[2][10]=='Definition of remission'
rows={i:r for i,r in enumerate(raw,1) if i>=4 and r[0]}
by_id=defaultdict(list)
for i,r in rows.items():
    by_id[r[0]].append(i)
assert len(rows)==1199 and len(by_id)==522
six=[i for i,r in rows.items() if r[10]=='HAMD=<6']
assert all(any(rows[j][2]=='agomelatine' for j in by_id[rows[i][0]]) for i in six)
print('six',len(six),len(set(rows[i][0] for i in six)))
for key,ids in by_id.items():
    if len({rows[i][10] for i in ids})>1:
        print('mixed',key,ids,[rows[i][10] for i in ids])

specs=[
    ('a',10,[250,248,249,251],'56f9b296a539f480f05f2733bfa0f69f2dbe9b6d23957e5f90a55db0ae212b35'),
    ('b',8,[254,252,253,255],'bc8cc41459ffb3ee117b1f15f95a35f5e2ecd1d6486e16a1bf8349cc3a3fc8c7')]
def gap(i,j):
    return 100*(rows[i][6]/rows[i][3]-rows[j][6]/rows[j][3])
for letter,page,ids,expected in specs:
    link='https://benmeg.com/archives/rxarchives.org/duloxetine%20%28Cymbalta%29/4091{}_online.pdf'.format(letter)
    doc=fetch(link,letter+'.pdf')
    assert sha256(doc).hexdigest()==expected
    pages=PdfReader(BytesIO(doc)).pages
    # Text extraction maps the inequality glyph to d. Inspect rendered page 2.
    assert re.search(r'endpoint score (?:of )?d7',' '.join(pages[1].extract_text().split()))
    text=' '.join(pages[page-1].extract_text().split())
    block=text.split('HAMD17 Remission Rate')[1]
    den=[int(x) for x in re.findall(r'n=(\d+)',block.split('Remitters')[0])]
    num=[int(x) for x in re.findall(r'(\d+) \(\d+%\)',block.split('Remitters')[1])[:4]]
    assert [rows[i][2] for i in ids]==['placebo','duloxetine 40mg','duloxetine 80mg','paroxetine']
    assert den==[rows[i][8] for i in ids] and num==[rows[i][6] for i in ids]
    print(letter,num,den,'80 vs paroxetine pp',gap(ids[2],ids[3]))
print('equal study mean pp',(gap(249,251)+gap(253,255))/2)
for i in [23,24,39,40]:
    print(i,rows[i][10],rows[i][6],rows[i][8],round(100*rows[i][6]/rows[i][8],1))

# Optional replay beside the published cross.py, check.py and griselda.py.
# Use the same hash-checked workbook. Change the in-memory remission label only.
if Path(__file__).with_name("cross.py").exists():
    import tempfile
    from contextlib import redirect_stdout
    with tempfile.TemporaryDirectory() as folder:
        workbook=Path(folder)/'data.xlsx'
        workbook.write_bytes(buf)
        with redirect_stdout(StringIO()):
            sys.argv[1:]=[str(workbook)]
            import cross
        for harmonise in (False,True):
            if harmonise:
                for i in range(248,252):
                    r=list(cross.rows[i])
                    r[10]='HAMD=<7or8'
                    cross.rows[i]=tuple(r)
            rec=list(cross.scan())
            for placebo in (False,True):
                subset=[r for r in rec if r['control']==placebo and r['ok'] and r['clean'] and r['aligned']]
                print('harmonised',harmonise,'placebo',placebo,cross.summary(subset))
