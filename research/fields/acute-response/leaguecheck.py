"""Screen complete triangles in public JATS tables. Flags require manual review."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def clean(c):
    return ' '.join(''.join(c.itertext()).split()).replace('−','-').replace('–','-')

def number(s):
    m=re.match(r'^([+-]?\d+\.\d{1,5})\s*[\[(]',s)
    if not m:
        return None
    x=m[1]
    d=F(1,2*10**len(x.split('.')[1]))
    return F(x)-d,F(x)+d

def scan(t):
    rows=[[clean(c) for c in r] for r in t.findall('.//tr')]
    for offset in (0,1):
        a=rows[offset:]
        n=len(a)
        if not 4<=n<=60 or not all(len(r) in (n,n+1) for r in a):
            continue
        if offset:
            names=[r[0] for r in a]
            if not all(len(r)==n+1 for r in a) or rows[0][1:n]!=names[:-1]:
                continue
            a=[r[1:] for r in a]
        else:
            if not all(len(r)==n for r in a):
                continue
            names=[r[i] for i,r in enumerate(a)]
            if any(number(x) for x in names):
                continue
        if len(set(names))!=n or not all(names):
            continue
        for side in ('lower','upper'):
            v={(i,j):number(a[j][i] if side=='lower' else a[i][j]) for i,j in combinations(range(n),2)}
            if None in v.values():
                continue
            bad=[[],[]]
            for i,j,k in combinations(range(n),3):
                (x,y),(u,w),(p,q)=v[i,j],v[j,k],v[i,k]
                if x+u>q or y+w<p:
                    bad[0].append((i,j,k))
                if min(y,w,q)<=0 or max(x,0)*max(u,0)>q or y*w<p:
                    bad[1].append((i,j,k))
            yield side,n,len(bad[0]),len(bad[1]),names,bad

def tables(file):
    for t in ET.parse(file).findall('.//table-wrap'):
        for result in scan(t):
            yield t.attrib.get('id'),result

# Europe PMC search snapshot, restricted to records carrying a PMCID.
QUERY='TITLE:"network meta-analysis" AND (TITLE:depression OR TITLE:depressive OR TITLE:antidepressant*) AND OPEN_ACCESS:Y AND FIRST_PDATE:[2020-01-01 TO 2026-12-31]'
IDS="""PMC10020338 PMC10076680 PMC10161596 PMC10163538 PMC10272399 PMC10298765 PMC10357793 PMC10382276
PMC10404055 PMC10443772 PMC10519518 PMC10539522 PMC10552327 PMC10566234 PMC10585267 PMC10588757
PMC10596451 PMC10603201 PMC10686497 PMC10729247 PMC10749367 PMC10800705 PMC10870815 PMC10879425
PMC10887713 PMC10932760 PMC10977598 PMC10984524 PMC10988162 PMC11021639 PMC11027129 PMC11049765
PMC11078724 PMC11124676 PMC11131084 PMC11157862 PMC11163656 PMC11177425 PMC11229230 PMC11266190
PMC11293035 PMC11304886 PMC11311502 PMC11337322 PMC11377144 PMC11404177 PMC11423827 PMC11462779
PMC11606339 PMC11645909 PMC11647468 PMC11718295 PMC11814878 PMC11840898 PMC11891107 PMC11967053
PMC12016670 PMC12017484 PMC12032262 PMC12065250 PMC12087167 PMC12087524 PMC12094663 PMC12122648
PMC12180811 PMC12206548 PMC12265233 PMC12329222 PMC12332749 PMC12338193 PMC12345471 PMC12352168
PMC12355415 PMC12355465 PMC12370225 PMC12381835 PMC12397251 PMC12401970 PMC12447803 PMC12451044
PMC12462009 PMC12479949 PMC12506116 PMC12558627 PMC12577281 PMC12666691 PMC12679154 PMC12685696
PMC12687036 PMC12700085 PMC12706584 PMC12717826 PMC12739755 PMC12742106 PMC12757253 PMC12783206
PMC12786183 PMC12790147 PMC12883158 PMC12890675 PMC12918560 PMC12920435 PMC12924453 PMC12950660
PMC12983778 PMC13041466 PMC13043389 PMC13076089 PMC13096043 PMC13111961 PMC13126706 PMC13135953
PMC13137130 PMC13175843 PMC13183694 PMC13202787 PMC13234426 PMC13236815 PMC13243028 PMC13243066
PMC13245491 PMC13253268 PMC13255515 PMC13257980 PMC13259812 PMC13264846 PMC13284056 PMC13290808
PMC13337984 PMC13393424 PMC13395444 PMC13421397 PMC13423873 PMC13429777 PMC13434865 PMC13444651
PMC13461123 PMC13478091 PMC13499735 PMC13505125 PMC13506528 PMC13507520 PMC13522133 PMC13562017
PMC13570530 PMC13572290 PMC13588201 PMC13624225 PMC13624367 PMC13645019 PMC13655782 PMC13664296
PMC13678488 PMC13727528 PMC13736492 PMC13748327 PMC13751929 PMC13813701 PMC13839738 PMC13847897
PMC13848157 PMC13855519 PMC13897917 PMC6978196 PMC7035073 PMC7238659 PMC7402874 PMC7402887
PMC7505372 PMC7523835 PMC7523874 PMC7564195 PMC7676811 PMC7722645 PMC7769370 PMC7791666 PMC7861530
PMC7883869 PMC7934491 PMC7955847 PMC7988455 PMC8112003 PMC8129113 PMC8167667 PMC8191520 PMC8220855
PMC8281269 PMC8415987 PMC8506850 PMC8531252 PMC8535380 PMC8544545 PMC8568455 PMC8606787 PMC8702293
PMC8758270 PMC8896517 PMC9016400 PMC9019785 PMC9185417 PMC9188369 PMC9257333 PMC9282060 PMC9386738
PMC9486087 PMC9560062 PMC9655794 PMC9685718 PMC9691406 PMC9710843 PMC9729529 PMC9751374 PMC9756168
PMC9772645 PMC9790988 PMC9806231 PMC9806485 PMC9812779 PMC9816906 PMC9911126 PMC9943006""".split()

def download(folder):
    from urllib.request import urlopen
    from time import sleep
    folder.mkdir(parents=True,exist_ok=True)
    for i in IDS:
        f=folder/(i+'.xml')
        if f.exists():
            continue
        for url in (f'https://pmc-oa-opendata.s3.amazonaws.com/{i}.1/{i}.1.xml',
                    f'https://www.ebi.ac.uk/europepmc/webservices/rest/{i}/fullTextXML'):
            sleep(.5)
            try:
                data=urlopen(url,timeout=30).read()
                ET.fromstring(data)
            except (OSError,ET.ParseError):
                continue
            f.write_bytes(data)
            break
        if not f.exists():
            raise RuntimeError(i)

if __name__=='__main__':
    from hashlib import sha256
    import sys
    folder=Path(sys.argv[1])
    if '--fetch' in sys.argv:
        download(folder)
    assert len(set(IDS))==len(IDS)==221
    rows=[]
    for i in sorted(IDS):
        for tid,(side,n,a,b,names,bad) in tables(folder/(i+'.xml')):
            rows.append((i,tid,side,n,a,b))
            if i=='PMC11266190' and tid=='tab3':
                assert a==21 and {names[k] for k in set.intersection(*map(set,bad[0]))}=={'Dance'}
            if i=='PMC12890675' and tid=='T3':
                assert a==6 and {names[k] for k in set.intersection(*map(set,bad[0]))}=={'Multicomponent interventions','ACT'}
    output=''.join(' '.join(map(str,r))+'\n' for r in rows)
    print(output,end='')
    for group in (rows,[r for r in rows if min(r[-2:])>0]):
        print('papers, tables, triangles',len({r[0] for r in group}),len({r[:2] for r in group}),len(group))
    print('screen digest',sha256(output.encode()).hexdigest())
