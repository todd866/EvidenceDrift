"""Compare published site classifications with evidence about hospital volume."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

SOURCES = {
    23: ('97146da7e976b33be250e230aada603f002f35cbf9ee489f04bb8cc76d9ea1e2',
         'Amsterdam UMC loc. VUmc|HagaZiekenhuis|LUMC|HMC Westeinde|Maastricht UMC+|Isala|MST|Amsterdam UMC loc. AMC|ETZ Elisabeth|UMC Groningen|UMC Utrecht|Erasmus MC|Radboud UMC'),
    24: ('ae6908556701bd4e2d632f3d166387e19dd8577de41f0db6a3a24c051a3b7f04',
         'LUMC|HMC Westeinde|MUMC+|Isala - Zwolle|UMCG|MST|ETZ|Erasmus MC|AmsterdamUMC|UMCU|Radboudumc')
}


def sites(root, year):
    digest, labels = SOURCES[year]
    path = root / f'nl{year}.pdf'
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('source revision changed')
    page = subprocess.check_output(['pdftotext','-layout','-f','23','-l','23',str(path),'-'], text=True)
    if '240 patiënten' not in page:
        raise ValueError('missing benchmark')
    result = {}
    for label in labels.split('|'):
        value, = re.findall(re.escape(label)+r'[ \t]+(\d+)[ \t]*$',page,re.M)
        result[label] = int(value)
    return result


def earlier(root):
    path=root/'nl22.pdf'
    if hashlib.sha256(path.read_bytes()).hexdigest() != 'c00dae42b91454f020ae78ffbc92a95ee0535d30a295f6d2e5522b574cfefada':
        raise ValueError('source revision changed')
    page=subprocess.check_output(['pdftotext','-raw','-f','65','-l','65',str(path),'-'],text=True)
    if 'Figuur 22' not in page or '240 patiënten' not in page:
        raise ValueError('wrong figure')
    # The chart stores bar labels before y-axis ticks in PDF reading order.
    labels=re.search(r'(?m)^((?:[0-9 ]+\n)+)0\n100\n200\n300\n400\n500\n600$',page)
    values=list(map(int,labels[1].split()))
    if len(values)!=13 or values!=sorted(values):
        raise ValueError('unexpected figure layout')
    return values


def band(values, rule=240):
    values = tuple(values)
    if not values or any(type(v) is not int or v < 0 for v in values):
        raise ValueError('expected site counts')
    return (max((v+1 for v in values if v < rule), default=0),
            min((v for v in values if v >= rule), default=None))


def review(root):
    tabs = ET.parse(root/'PMC10455163.1.xml').findall('.//table-wrap')
    def rows(i):
        return [[' '.join(''.join(c.itertext()).split()) for c in tr]
                for tr in tabs[i].findall('.//tr')]
    counts = {int(re.search(r'\[(\d+)\]',r[0])[1]):int(r[3].replace(',','')) for r in rows(1)[1:]}
    votes = {}
    for row in rows(3):
        if 'Outcome (Unadjusted)' in row:
            break
        if row[-1] in ('+','±'):
            votes[int(re.search(r'\[(\d+)\]',row[0])[1])] = row[-1]
    if set(counts)!=set(range(10,27)) or set(votes)!=set(counts)-{14,24,25,26}:
        raise ValueError('review frame changed')
    return sum(counts.values()), [k for k,v in votes.items() if v=='±'], sum(v=='+' for v in votes.values())


if __name__=='__main__':
    folder=Path(sys.argv[1])
    print('volume review',review(folder))
    combined=[]
    for year in SOURCES:
        data=sites(folder,year)
        print('volume',year,list(data.values()),band(data.values()))
        combined.extend(data.values())
    low,high=band(combined)
    back=earlier(folder)
    changes={k:sum((v>=k)!=(v>=240) for v in back) for k in range(low,high+1)}
    print('volume joint', (low,high), 'earlier', back, 'all years',band(combined+back))
    print('volume rejected',sum(v>0 for v in changes.values()),'max changed',max(changes.values()))
    if (low,high,band(combined+back),sum(v>0 for v in changes.values()),max(changes.values()))!=(225,268,(226,245),24,2):
        raise ValueError('site classification replay changed')
