"""Umbrella S10 ZIP, Yu JATS, Jiang JATS, umbrella JATS. See UMBREAST.md."""
import sys,hashlib
for path,pin in zip(sys.argv[1:],[
"4f5165ef2e71b6e72f3357afee1eb956d2777d9f914d60ca76c371cc2998f280",
"b193c9b64559d7c06b942e90f8bedbdc9a938797edd5042aee3a36c1204a6e98",
"6bd3ecee75351db76fc60bffdea20a149a3da20b4c54e6d74481ccd1d356af55",
"fe1637e1a852019dea7e443a38fcefdc6782522a37c5e11ecb07e1975058c933"],strict=True):
    with open(path,"rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==pin
import zipfile,io,xml.etree.ElementTree as E,re
z=zipfile.ZipFile(sys.argv[1])
r=E.fromstring(zipfile.ZipFile(io.BytesIO(z.read('Supplementary Material, Table 10.docx'))).read('word/document.xml'))
rows=[[''.join(c.itertext()) for c in row.findall('{*}tc')] for row in r.findall('.//{*}tr')]

from collections import Counter
def number(x):return int(x.replace(',',''))
groups={}
for r in rows[1:]:
    if r[0]:group=int(r[0])
    groups.setdefault(group,[]).append((r[8],number(r[4]),number(r[5])))
def totals(items):
    items=list(items)
    return tuple(sum(row[i] for row in items) for i in (1,2))
assert len(groups)==22 and sum(map(len,groups.values()))==30
allrows=totals(rows_ for g in groups.values() for rows_ in g)
body=' '.join(' '.join(E.parse(sys.argv[4]).find('body').itertext()).split())
assert allrows==(28765,17254)
assert all(f'{n:,}' in body for n in allrows)
print('all',allrows, sum(allrows))
print('repeated sources',[(g,groups[g]) for g in groups if len(groups[g])>1])
nested=totals(row for i in (10,11) for row in groups[i][1:])
assert nested==(2213,1795)
print('nested',nested,sum(nested),'remaining',tuple(a-b for a,b in zip(allrows,nested)))
def table(path):
    return [[''.join(c.itertext()).strip() for c in row] for row in
        E.parse(path).findall('.//table-wrap')[0].findall('.//tr')[1:]]
genes=['MALAT1','H19','HOTAIR']
yu=table(sys.argv[2])
# Two Peng strata are adjacent in XML text. For Liu et al. count the
# 60/40 BC-control comparison, not the TNBC vs non-TNBC comparison.
sizes=[(86,60),(60,40),(78,40),(36+120,26+81),(68,68),(30,42),(70,86),(102,96),(97,86),(88,100)]
assert [r[4] for r in yu]==['86/60','60/4025/35','78/40','36/26120/81','68/68','30/42','70/86','102/96','97/86','88/100']
assert totals([('',*size) for size in sizes])==groups[10][0][1:]
jiang=table(sys.argv[3])
for i in (10,11):
    for gene,reported_n,reported_c in groups[i][1:]:
        assert gene in genes
        if i==10:
            sizes_g=[(gene,*sz) for r,sz in zip(yu,sizes,strict=True) if gene in r[6]]
        else:
            sizes_g=[]
            for r in jiang:
                if gene in r:
                    tp,fp,fn,tn=map(int,r[-5:-1])
                    sizes_g.append((gene,tp+fn,fp+tn))
        print(i,gene,len(sizes_g),totals(sizes_g),'reported',reported_n,reported_c)
        assert totals(sizes_g)==(reported_n-(10 if (i,gene)==(11,'HOTAIR') else 0),reported_c)

# Precision comparison using the displayed endpoints, not a re-fit.
for old,new in [((.81,.88),(.84,.86)),((.69,.82),(.75,.79))]:
    print("source / umbrella width",round((old[1]-old[0])/(new[1]-new[0]),2))
