"""S10, umbrella XML, Wang F, Hou, Liu X XML, Hou table image and S12 ZIP."""
import hashlib,sys
for file,pin in zip(sys.argv[1:],[
"4f5165ef2e71b6e72f3357afee1eb956d2777d9f914d60ca76c371cc2998f280",
"fe1637e1a852019dea7e443a38fcefdc6782522a37c5e11ecb07e1975058c933",
"b4c5c759c557a027eaf76688fb3e1043e5f76db30a3320561fc45e9150e0e318",
"c5d5abf0582550ddf0ed7371ea81a5f2cf3c38ada478e5bd20402671ebe074e0",
"c5af7f30123dd24ba7ad6f0d71ea8a95da4d68c2ab778af9ca092351c8dca67b",
"2cbe8a8ad163f73909d14e87f750bf39aa45251d9fe1a23f48539a89139d67e3",
"ae4e03f8ad701464dafe45a2afa01e33394c113a2bc2047d0260750c5878ce4b"],strict=True):
    with open(file,"rb") as f:assert hashlib.file_digest(f,'sha256').hexdigest()==pin
import zipfile,io,xml.etree.ElementTree as E,re
z=zipfile.ZipFile(sys.argv[1])
r=E.fromstring(zipfile.ZipFile(io.BytesIO(z.read('Supplementary Material, Table 10.docx'))).read('word/document.xml'))
rows=[[''.join(c.itertext()) for c in row.findall('{*}tc')] for row in r.findall('.//{*}tr')]

assert 'Supplementary Material, Fig 12.tif' in zipfile.ZipFile(sys.argv[7]).namelist()
studies={int(a[0]):(int(a[4].replace(',','')),int(a[5]),float(a[9]),float(a[10])) for a in rows[1:] if a[8]=='miR-155'}
assert set(studies)=={4,7,20,22}
umbrella=E.parse(sys.argv[2])
assert 'Retracted:' in ''.join(umbrella.find(".//ref[@id='B119']").itertext())
for p in umbrella.findall('.//body//p'):
    if '28,765' in ''.join(p.itertext()):assert 'B119' in [x.get('rid') for x in p.findall('.//xref')]
def table(n):
    return [[''.join(c.itertext()) for c in t] for t in E.parse(sys.argv[n]).findall('.//table-wrap')[0].findall('.//tr')]
wang={r[0].split()[0]:tuple(map(int,re.findall(r'\d+',r[2]))) for r in table(3)[1:]}
# Manual BC rows, Hou Table 1.
hou={'Sun':(103,55),'Eichelser':(152,40),'Mar-Aguilar':(61,10),'Zhao':(20,10),
     'Erbes':(24,24),'Shaker':(100,30)}
liu=[(r[0].split()[0],int(r[4]),int(r[7])) for r in table(5)[2:]]
for g,entries in [(22,wang.values()),(20,hou.values()),(7,[r[1:] for r in liu])]:
    assert tuple(map(sum,zip(*entries)))==studies[g][:2]
known={'Sun':'23071695','Mar-Aguilar':'23334650','Eichelser':'23748853',
       'Erbes':'25886191','Shaker':'25644077'}
extra=[0,0]
for name,pmid in known.items():
    sources=[4,5]
    if name in wang:
        assert wang[name]==hou[name]
        sources.append(3)
    for i in sources:
        assert any(pmid in ''.join(x.itertext()) for x in E.parse(sys.argv[i]).findall('.//ref'))
    assert [r[1:] for r in liu if r[0]==name]==[hou[name]]
    for j in (0,1):extra[j]+=hou[name][j]*(len(sources)-1)
    print(name,pmid,hou[name],len(sources))
print('excess contributions',extra)
for ids in [[4,7,20,22],[7,20,22]]:
    t=[studies[i] for i in ids]
    print(ids,[sum(a[j] for a in t) for j in range(2)],
          [sum(a[j]*a[j+2] for a in t)/sum(a[j] for a in t) for j in range(2)])
