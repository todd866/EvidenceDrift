"""Recompute the Danish inventory summaries from the publisher's HTML."""
import hashlib
import re
import sys
from fractions import Fraction
from html import unescape
from pathlib import Path

def clean(html):
    return ' '.join(unescape(re.sub('<[^>]+>', ' ', html)).split())

def read(root):
    page=clean((root/'splash').read_text(encoding='utf-8'))
    html=(root/'tab2').read_text(encoding='utf-8')
    rows=[[clean(cell) for cell in re.findall('<t[dh].*?</t[dh]>',row,re.S)]
          for row in re.findall('<tr.*?</tr>',html,re.S)]
    assert rows[0][2:5]==['Mesolithic','Mesolithic-Neolithic','Neolithic']
    assert [row[0].split()[0] for row in rows[2:]]==[
        'In','Unstratified','Graves','Single','Votive','Miscellaneous','Total','%','Presence']
    matrix=[[int(x.replace('−','0')) for x in row[1:8]] for row in rows[2:] if row[0]!='%']
    assert all(sum(row[:6])==row[6] for row in matrix)
    assert [sum(col) for col in zip(*matrix[:6])]==matrix[6]
    def get(pattern):
        return int(re.search(pattern,page)[1])
    total=get(r'Currently there are (\d+) archaeological finds')
    single=get(r'The great majority, (\d+) \(')
    settlement=get(r'settlement comprise (\d+) records')
    chron=page.split('In terms of chronology and disregarding the ')[1].split(' (Table')[0]
    periods=list(map(int,re.findall(r'\b\d+\b',re.sub(r'\(\d+\.\d+%\)','',chron))))
    assert len(periods)==6
    examples=page.split('Notable examples of underwater site density')[1].split('radius on the uplifted')[0]
    values=re.findall(r'\b(?:[0-9]+|seven|nine)\b',examples)
    assert values==['14','2','seven','1','nine','1','33','5']
    print('relative to uplifted comparator, count per radius and per disc area')
    for count,radius in [(14,2),(7,1),(9,1)]:
        print(count,radius,'%.3f %.3f'%(count*5/(radius*33),count*25/(radius**2*33)))
    print('numerical input digest',hashlib.sha256(str((matrix,total,single,settlement,periods)).encode()).hexdigest())
    print('prose total, summed periods, single, settlement, single percent',total,sum(periods),single,settlement,round(100*single/total,2))
    print('table total, single, settlement, indeterminate',matrix[6][-1],matrix[3][-1],matrix[0][-1],matrix[6][5])
    return matrix

def scenarios(m,n,am,other):
    # Assign x of am settlement rows and y of other rows to the earlier period.
    for x in range(am+1):
        for y in range(other+1):
            a,A=m[0]+x,m[1]+x+y
            b,B=n[0]+am-x,n[1]+am-x+other-y
            yield Fraction(a,A)-Fraction(b,B),a,A,b,B

def run(root):
    table=read(root)
    total=table[6]
    for name,i in [('all',6),('settlement',0),('single',3),('human bone',2),('organics',7)]:
        row=table[i]
        m,mn,n,u=[row[j] for j in (1,2,3,5)]
        print(name,'M N ratio minimum M-minus-N',m,n,round(m/n,3),m-n-mn-u)
    row=table[0]
    m,n=[(row[j],total[j]) for j in (1,3)]
    def report(a,A,b,B):
        print('M and N settlement shares, gap points, odds ratio',
              '%.3f %.3f %.3f %.3f'%(100*a/A,100*b/B,100*(a/A-b/B),a*(B-b)/((A-a)*b)))
    report(*m,*n)
    cases=list(scenarios(m,n,row[2],total[2]-row[2]))
    print('assignments',len(cases))
    _,a,A,b,B=min(cases)
    report(a,A,b,B)
    report(*max(cases)[1:])
    # Keep remaining unknowns outside the comparison. One extra N settlement
    # or one extra M non-settlement each reduces the cross-product margin.
    print('extra N settlements or M other rows to reach parity separately',
          -(-(a*B-b*A)//(A-a)),-(-(a*B-b*A)//b))
    print('extra N settlements to reach parity from named periods only',
          -(-(m[0]*n[1]-n[0]*m[1])//(m[1]-m[0])))
if __name__=='__main__':
    run(Path(sys.argv[1]))
