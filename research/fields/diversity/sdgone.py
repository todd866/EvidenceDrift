"""Reconcile Locality 1 archives and compare retouched vs unretouched sizes."""
from pathlib import Path
import re,sys
from hashlib import sha256
from collections import Counter
import openpyxl,pymupdf
import numpy as np
from scipy.stats import t
from negev import curve, calibrate, BONE
from sdg import within

def contrast(n,means,sd,signs):
    v=np.array(sd)**2/np.array(n)
    delta=np.dot(means,signs)
    se=np.sqrt(v.sum())
    df=v.sum()**2/np.sum(v*v/(np.array(n)-1))
    w=t.ppf(.975,df)*se
    return delta,delta-w,delta+w,2*t.sf(abs(delta)/se,df)

def inputs(d):
    for file,h in [('one','423186af079005413cef24a85df6a9b7f80dad14b8cc82fd356bbb902d9f34e9'),
                   ('one.xlsx','026b7766f028cf06ba48b67603f1708bd11acfe22f68a68c76a120b00aea95f4'),
                   ('history.pdf','8c537d1003a7c9ead2947e345e4450fe27e50b2a4160d0a5e27d0d7562cc39bf')]:
        assert sha256((d/file).read_bytes()).hexdigest()==h
    book=openpyxl.load_workbook(d/'one.xlsx',read_only=True)
    names,*rows=list(book.active.values)
    book.close()
    print(names,len(rows),len(set(rows)),len(set(x for x,y,z in rows)),Counter((y,z) for x,y,z in rows))
    paper=(d/'one').read_text()
    assert '38/181' in paper and '160/1117' in paper and '5476 (100%)' in paper
    r=paper.split('t005 Table')[1].split('Typological categories')[1].splitlines()[1:16]
    for line in r:
        name,*values=line.split('\t')[:5]
        total,*parts=[int(x.split()[0]) for x in values]
        if total!=sum(parts): print(name,total,parts)
    table=paper.split('t006 Table')[1].split('Length\t')[1].split('\n\n')[0]
    n=list(map(int,re.findall(r'n = (\d+)',table)))
    a=[re.search(r'(?:Unretouched|Retouched)[^\t]*\t([.\d]+)\t([.\d]+)',line).groups()
       for line in table.splitlines()]
    assert n==[937,179,349,57] and len(a)==12
    with pymupdf.open(d/'history.pdf') as doc:
        dates=' '.join((doc[5].get_text()+doc[6].get_text().split('SDG 2')[0]).split())
    matches=re.findall(r'(L\d{4}|IEE\d+) [\d.]+ Sediment OSL (north|west) section ([\d,]+) ± ([\d,]+) ([\d,]+)–([\d,]+) (Accepted|Rejected)',dates)
    assert len(matches)==16 and 'UGAMS-9682 6.5 Charcoal AMS north section 36,200 ± 140' in dates
    return n,np.array(a,float).reshape(3,4,2),matches

def report(d):
    n,a,dates=inputs(d)
    print('retouch % blade, flake')
    for b,f in [(38/181,160/1117),(n[3]/sum(n[2:]),n[1]/sum(n[:2]))]:
        print(round(100*b,2),round(100*f,2))
    print('mm mean difference, 95% limits, two-sided Welch p')
    for key,mat in zip(['length','width','thickness'],a):
        m,s=mat.T
        for label,j,k,sign in [('flake',0,2,[-1,1]),('blade',2,4,[-1,1]),
                                 ('interaction',0,4,[1,-1,-1,1])]:
            result=contrast(n[j:k],m[j:k],s[j:k],sign)
            print(key,label,*[f'{x:.6g}' for x in result])
    for ident,side,m,s,hi,lo,status in dates:
        m,s,hi,lo=[int(x.replace(',','')) for x in (m,s,hi,lo)]
        if (m+s,m-s)!=(hi,lo):print('asymmetric',ident,m,s,hi,lo)
    for subset in ['Accepted','all']:
        for side in ['north','west']:
            ages=[int(r[2].replace(',','')) for r in dates if r[1]==side and subset in ('all',r[-1])]
            print(subset,side,ages,'median',np.median(ages))
    c=curve(d.parent/'intcal20')
    x=calibrate(c,36200,140)
    y=calibrate(c,*BONE['Tianyuan'][:2])
    print('UGAMS-9682 and Tianyuan equal-tail 95.4%, median in middle')
    for p in (x,y):print(*np.searchsorted(p.cumsum(),[.023,.5,.977]))
    for w in [500,1000,2000]: print(w,round(100*within(x,y,w),3))

if __name__=='__main__':report(Path(sys.argv[1]))
