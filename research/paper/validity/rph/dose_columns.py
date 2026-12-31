"""Manual source crosswalk with layout and numeric checks on ESHRE Annex 6."""
import csv
from pathlib import Path
import re
import sys

# page, source analysis, higher and lower IU, n, estimate, interval, left & right risks /1000.
# Rows in PDF order. II is Oudshoorn, numbered analyses are Ngwenya 2024.
DATA=[
(6,'II','150','100',521,.953,.850,1.070,695,663),
(6,'3.1.1','150','100',521,.98,.66,1.46,255,251),
(6,'3.2.1','150','100',521,.72,.16,3.19,16,11),
(8,'2.1.1','200','100',522,.88,.57,1.36,204,184),
(8,'2.1.2','225/200','150',686,.98,.70,1.36,309,305),
(8,'2.1.4','300','150',37,.80,.19,3.42,294,250),
(8,'2.1.3','300','225',135,.65,.32,1.32,397,300),
(8,'2.5.1','200','100',522,.62,.21,1.87,31,19),
(8,'2.5.2','225/200','150',740,1.21,.51,2.85,27,32),
(8,'2.5.3','300','225',135,.67,.11,3.99,44,30),
(10,'1.1.1','300/450','150',538,1.20,.78,1.86,195,225),
(10,'1.1.2','400/450','300',62,.77,.19,3.19,161,129),
(10,'1.1.3','600','450',356,1.33,.71,2.52,108,139)]
HEADS={6:('conventional','reduced-dose'),8:('higher','lower'),10:('300/450IU','150IU')}


def compare(left,right,high,low,numerator):
    labels={'higher':high,'lower':low,'conventional':high,'reduced-dose':low}
    x,y=(labels.get(a,a.removesuffix('IU')) for a in (left,right))
    if {x,y}!={high,low}:
        return 'different_doses'
    return 'matches' if y==labels[numerator] else 'reversed'


def audit(text):
    pages=text.split('\f')
    for p,(left,right) in HEADS.items():
        page=pages[p-1]
        header=page.split('Cumulative LBR')[0].split('Outcomes')[-1]
        if next(s.index(left) for s in header.splitlines() if left in s)>=next(s.index(right) for s in header.splitlines() if right in s):
            raise ValueError('changed columns')
        matches=list(re.finditer(r'\b(OR|RR)\s+(\d+\.\d+)\s+(\d+)\b',page))
        for m,r in zip(matches,(row for row in DATA if row[0]==p),strict=True):
            _,source,high,low,n,e,l,h,a,b=r
            block=page[:m.start()].split('\n\n')[-1]+page[m.start():].split('\n\n')[0]
            ci=re.search(r'\((\d+\.\d+) to (\d+\.\d+)\)',block)
            cells=sorted((v.start(),int(v[1])) for line in block.splitlines()
                         for v in re.finditer(r'(\d+) per 1,000',line))
            if ([x for _,x in cells]!=[a,b] or not ci or
                (m[1],int(m[3]),float(m[2]),float(ci[1]),float(ci[2]))!=
                ('RR' if source=='II' else 'OR',n,e,l,h)):
                raise ValueError((source,cells))
            direction='lower' if source=='II' else 'higher'
            status=compare(left,right,high,low,direction)
            yield [*r,direction,left,right,status]


if __name__=='__main__':
    rows=list(audit(Path(sys.argv[1]).read_text()))
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('page source high low n ratio lo hi left_risk right_risk numerator left right status'.split())
    writer.writerows(rows)
