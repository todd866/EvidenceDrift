"""Babitonga summary reanalysis. See BAYDIET.md for assumptions."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
import sys
import openpyxl
from scipy.stats import kruskal

HASHES=('8f37cc077bd902ccdf95a5b77713dcfb36f5ae9fb41fefb9496d02b27e813413',
        '9290886ab76e8a2e3bed2b940efd7a64f12955072b6925c70788af0ae12b771d')
SITES={'Enseada I':(1,8),'Forte Marechal Luz':(3,7)}

def read(root):
    for i,h in enumerate(HASHES,2):
        assert sha256((root/f'diet{i}.xlsx').read_bytes()).hexdigest()==h
    sh=openpyxl.load_workbook(root/'diet2.xlsx',read_only=True,data_only=True).worksheets[1]
    # Last cell with a value in this pinned sheet is in row 74. Remaining rows have formatting.
    rows=[]
    for r in sh.iter_rows(min_row=2,max_row=74,values_only=True):
        if not r or not r[0]:
            continue
        assert r[6] in ('ENC','LNC','C')
        vals=[F(str(v).replace(',','.')) for v in r[8:10]]
        rows.append((r[0],r[6],r[7]=='Dentine',*vals))
    assert len(rows)==73
    sheets=openpyxl.load_workbook(root/'diet3.xlsx',read_only=True,data_only=True).worksheets
    summaries=[]
    for i,j in [(0,3),(2,4)]:
        summaries.append({r[1]:r[j] for r in sheets[i].values if r[2]=='MarineResources'})
    return rows,summaries

def sums(values,k):
    # Count subsets of fixed size by sum. Equal measurements retain multiplicity.
    levels=[Counter() for _ in range(k+1)]
    levels[0][0]=1
    for v in values:
        for i in range(k,0,-1):
            for x,n in levels[i-1].items():
                levels[i][x+v]+=n
    return levels[k]

def diff(a,b):
    return sum(b)/len(b)-sum(a)/len(a)

def exact(groups):
    dist={0:1}
    observed=0
    for a,b,w in groups:
        observed+=w*diff(a,b)
        combined=a+b
        total=sum(combined)
        out=Counter()
        for x,n in sums(combined,len(b)).items():
            d=w*(F(x,len(b))-F(total-x,len(a)))
            for prior,m in dist.items():
                out[prior+d]+=n*m
        dist=out
    pairs=sum(dist.values())
    tail=sum(n for x,n in dist.items() if abs(x)>=abs(observed))
    return float(observed),pairs,tail,tail/pairs

def run(root):
    rows,summary=read(root)
    print(Counter(r[1] for r in rows))
    for j in (3,4):
        print('carbon' if j==3 else 'nitrogen')
        e,l,c=([r[j] for r in rows if r[1]==p] for p in ('ENC','LNC','C'))
        for a,b in [(e+l,c),(e,l),(l,c)]:
            p=kruskal(list(map(float,a)),list(map(float,b))).pvalue
            print(len(a),len(b),'difference %.4f p %.7f'%(diff(a,b),p))
        groups=[]
        for site in SITES:
            for tooth in (False,True):
                a,b=([r[j] for r in rows if r[:3]==(site,p,tooth)] for p in ('LNC','C'))
                if a and b:
                    print(site,'dentine' if tooth else 'bone',len(a),len(b),'%.4f'%diff(a,b))
                    groups.append((a,b,F(1,4) if tooth or site=='Forte Marechal Luz' else F(1,2)))
        assert sum(w for a,b,w in groups)==1
        print('balanced delta %.4f assignments %d tail %d p %.6f'%exact(groups))
    for site,(i,j) in SITES.items():
        p,c=summary
        print(site,'marine protein',p[i],p[j],'energy',c[i],c[j])
        for later in (0,10,20):
            boundary=100-p[j]*(100-later)/p[i]
            print('other marine later %d%%, earlier break-even %.3f%%'%(later,boundary))

if __name__=='__main__':
    run(Path(sys.argv[1]))
