"""Reconcile calls by accession in miRBiT ST2,3,5,6. ZIP then GSE112264, GSE164174, GSE73002."""
import csv,gzip,hashlib,io,sys,zipfile
from collections import Counter
from decimal import Decimal
for path,pin in zip(sys.argv[1:],["ff31378e5cdde4fb28a5ee801ee0f0091872f5673676a660abf9aaa749881da7",
"d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91",
"a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e",
"822c58065e22a5f463d6efc50abc05b8c8e8d977365c38744c9b6bbe0d4ad483"],strict=True):
    with open(path,"rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==pin
z=zipfile.ZipFile(sys.argv[1])
def read(i):
    rows=list(csv.reader(io.StringIO(z.read(f"ST{i}.csv").decode())))[1:]
    out={}
    for key,p,q,call,tie in rows:
        assert key not in out and Decimal(p)!=Decimal(q)
        pos,neg=("cancer","non_cancer") if i<5 else ("cancer/benign","non_cancer/non_benign")
        assert call==(pos if Decimal(p)>Decimal(q) else neg)
        out[key]=(int(call==pos),Decimal(p),Decimal(q))
    return out
def metrics(
    case: list[Decimal], control: list[Decimal]
) -> tuple[int, int, float, float, float]:
    """Return (n_distinct, tied_pairs, auc, max_ba_threshold, max_ba_exact_map)."""
    if not case or not control:
        raise ValueError("case and control must be nonempty")

    cc, kc = Counter(case), Counter(control)
    n_case, n_ctrl = len(case), len(control)
    denom = 2 * n_case * n_ctrl
    scores = sorted(cc.keys() | kc.keys())

    tied_pairs = 0
    auc_num = 0
    case_above = n_case
    ctrl_below = 0
    best_thresh_num = n_case * n_ctrl
    best_map_num = 0

    for s in scores:
        c, k = cc[s], kc[s]
        thresh_num = case_above * n_ctrl + ctrl_below * n_case
        if thresh_num > best_thresh_num:
            best_thresh_num = thresh_num
        tied_pairs += c * k
        auc_num += c * (2 * ctrl_below + k)
        best_map_num += max(c * n_ctrl, k * n_case)
        case_above -= c
        ctrl_below += k

    return (
        len(scores),
        tied_pairs,
        auc_num / denom,
        best_thresh_num / denom,
        best_map_num / denom,
    )


assert metrics(
    [Decimal("1.0"), Decimal("2.0"), Decimal("3.0"), Decimal("3.0")],
    [Decimal("0.0"), Decimal("1.00"), Decimal("2.0"), Decimal("2.0")],
) == (4, 3, 0.78125, 0.75, 0.75)

assert metrics(
    [Decimal("1.0"), Decimal("1.0"), Decimal("2.0"), Decimal("3.0")],
    [Decimal("2.0"), Decimal("2.0"), Decimal("2.0")],
) == (3, 3, 0.375, 0.625, 0.875)

def compare(a,ids,labels,cases,controls):
    x,y=([a[k][1] for k,t in zip(ids,labels,strict=True) if k in a and t in group]
         for group in (cases,controls))
    print(len(x),len(y),x.count(1),y.count(1),metrics(x,y))
for i in (3,6):
    a=read(i)
    for path,case,control,ref in zip(sys.argv[2:],['Prostate Cancer','Gastric Cancer','breast cancer'],
        ['Negative prostate biopsy','Non-cancer A','benign breast disease'],
        ['non-Cancer','Non-cancer B','non-cancer'],strict=True):
        ids=labels=None
        with gzip.open(path,"rt") as f:
            for line in f:
                if line.startswith("!series_matrix_table_begin"):break
                v=line.strip().replace('"','').split("\t")[1:]
                if line.startswith("!Sample_supplementary_file"): urls=v
                if line.startswith("!Sample_geo_accession"):ids=v
                if line.startswith("!Sample_characteristics") and v[0].startswith(("disease state:","diagnosis:")):
                    labels=[x.split(": ")[1] for x in v]
        print(i,case)
        compare(a,ids,labels,{case},{control})
        compare(a,ids,labels,{case},{ref})

import urllib.request as u
a=read(4)
seen=set()
pool=[[],[]]
origin=[[],[]]
within=0
for n in '110317 85589 110651 134108-GPL18941 134108-GPL21263 117064 140249 120584 150693'.split():
    base=n.split('-')[0]
    url=f'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE{base[:-3]}nnn/GSE{base}/matrix/GSE{n}_series_matrix.txt.gz'
    with u.urlopen(url,timeout=30) as r,gzip.GzipFile(fileobj=r) as f:
        lines=[]
        for line in f:
            if line.startswith(b'!series_matrix_table_begin'):break
            if line.startswith((b'!Sample_geo_accession',b'!Sample_source_name',b'!Sample_characteristics_ch1\t"disease status:')):
                lines.append(line)
    fields=[line.decode().strip().replace('"','').split('\t')[1:] for line in lines]
    ids=fields[0]
    assert lines[0].startswith(b'!Sample_geo_accession') and len(set(ids))==len(ids)
    assert seen.isdisjoint(ids)
    seen.update(ids)
    print(n,len(ids),Counter(a[k][0] for k in ids if k in a))
    if n in ('110317','85589'):
        labels=fields[-1]
        print(Counter((t,a[k][0]) for k,t in zip(ids,labels,strict=True)))
        controls={t for t in labels if any(s in t for s in ['Benign','healthy control','cholelithiasis'])}
        compare(a,ids,labels,set(labels)-controls,controls)
    else:
        labels=['panel']*len(ids)
        controls={'panel'} if base in {'117064','140249','120584','150693'} else set()
    cohort=[(int(t in controls),a[k][1]) for k,t in zip(ids,labels,strict=True) if k in a]
    if cohort:
        cases=sum(g==0 for g,_ in cohort)
        within+=cases*(len(cohort)-cases)
        for g,value in cohort:
            pool[g].append(value)
            origin[g].append(Decimal(cases)/len(cohort))
print('within',within,'of',len(pool[0])*len(pool[1]),'series prevalence',metrics(*origin))
from scipy.stats import rankdata
def rank_auc(x,y):
    n=len(x)
    return (sum(rankdata([float(t) for t in x+y])[:n])-n*(n+1)/2)/(n*len(y))
for groups in (pool,origin):
    assert abs(rank_auc(*groups)-metrics(*groups)[2])<1e-10
print('pooled',list(map(len,pool)),metrics(*pool))
assert len(a)==5069 and seen.issuperset(a)
