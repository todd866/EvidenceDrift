"""Audit scheduled contrasts separately from outcome counts."""
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from fractions import Fraction
from dataclasses import dataclass


@dataclass(frozen=True)
class Schedule:
    consultation_months: int
    pickups_per_year: int


def classify(standard,intervention):
    if min(standard.consultation_months,intervention.consultation_months,
           standard.pickups_per_year,intervention.pickups_per_year)<=0:
        raise ValueError('unknown or impossible schedule')
    return (standard.consultation_months!=intervention.consultation_months,
            standard.pickups_per_year!=intervention.pickups_per_year)


def source(pmc):
    url=f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/PMC{pmc}.1.xml'
    with urlopen(url,timeout=35) as f:
        return ET.parse(f)


def table(doc,index):
    tab,=[t for t in doc.iter('table-wrap') if t.findtext('label')==f'Table {index}']
    return [[' '.join(''.join(c.itertext()).split()).replace('‐','-')
             for c in row] for row in tab.iter('tr')]


def require(check,where):
    if not check:
        raise ValueError('recheck '+where)


def arm(rows,field):
    label,c,i=next(r for r in rows if r[0]==field)
    _,rc,ri=next(r for r in rows if r[0]=='ART dispensing interval')
    def parse(s,r):
        return Schedule(int(s.removesuffix('-monthly')),int(r.split('(')[1].split()[0]))
    return parse(c,rc),parse(i,ri)


def outcomes(rows,field):
    part=rows[rows.index(['24 months'])+1:]
    _,c,i,*_=next(r for r in part if r[0]==field)
    return int(i.split()[0]),int(c.split()[0])


def audit():
    protocol,trial,review=map(source,[6664572,7749539,8982898])
    first=table(protocol,2)
    last=table(trial,1)
    require(first[0][1:]==['Standard of Care ACs','Intervention six-month ACs']
            and last[0][1:]==['Standard of care ACs','Intervention ACs'],'arm order')
    pair=arm(first,'Frequency of clinical assessments')
    require(pair==arm(last,'Frequency of clinical consultations')
            ==(Schedule(12,5),Schedule(12,2)),'planned schedules')
    review_rows=table(review,3)
    require(review_rows[1][:2]==['Clinical assessment appointment','ART dispensing visit']
            and [(r[1],r[4]) for r in review_rows[3:5]]==
            [('12 mo','6 mo'),('~6 mo','~2.5 mo (5/year)')],'review coding')
    require('2,150' in table(review,2)[1] and
            all(r[0].split()[0]==table(review,2)[1][0].split()[0] for r in review_rows[3:5]),
            'study linkage')
    text=' '.join(''.join(review.getroot().itertext()).split())
    require('Only 1 study compared 12-monthly clinical consultations to 6-monthly consultations' in text,
            'sole comparison')
    t3,t4=table(trial,3),table(trial,4)
    require(t4[t4.index(['24 months'])+1][1:3]==['SoC (N = 1173)','Intervention (N = 977)'],
            'assignment denominators')
    full=(977,1173)
    tested=outcomes(t4,'Viral load completed')
    suppressed=outcomes(t4,'Viral load suppressed')
    # Figure values transcribed from original plots. Check against trial counts.
    for figs,num,den,expected in [
        ('3/8',outcomes(t3,'Retained in care'),full,(905,977,1098,1173)),
        ('5A/9A',suppressed,full,(853,977,969,1173)),
        ('5B/9B',suppressed,tested,(853,887,969,999)),
        ('7/10',outcomes(t3,'Deceased'),full,(2,977,3,1173))]:
        require((num[0],den[0],num[1],den[1])==expected,figs)
        crude=Fraction(num[0]*den[1],den[0]*num[1])
        print(figs,expected,round(float(crude),4))
    print('consultation, refill contrast',classify(*pair))


if __name__=='__main__':
    audit()
