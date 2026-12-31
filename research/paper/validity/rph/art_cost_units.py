"""Reconstruct the analysis unit of hoad007 from Supplementary Table SIV."""
import csv
import hashlib
import itertools
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from statistics import mean, median
from zipfile import ZipFile
from scipy.stats import pearsonr

URL = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC10029849.1/hoad007_supplementary_data.docx'
SHA = '6a81328107d016c9b3658c3764714b2191abdc510d47a406c3538d255ee22cb8'
TARGET = {'AFR':2277, 'SEAR':3272, 'EMR':321}


def load(root):
    path = root/'hoad007.docx'
    raw = path.read_bytes() if path.exists() else urllib.request.urlopen(URL,timeout=60).read()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError('supplement changed')
    if not path.exists():
        path.write_bytes(raw)
    doc = ET.fromstring(ZipFile(path).read('word/document.xml'))
    for node in doc.iter():
        node.tag = node.tag.split('}')[-1]
    table = list(doc.iter('tbl'))[3]
    rows = [[''.join(x.text or '' for x in cell.iter('t')).strip()
             for cell in row.findall('tc')] for row in table.findall('tr')]
    if len(rows)!=30 or rows[0][5]!='% Cost of treatment/GDP per capita':
        raise ValueError('check SIV structure')
    data = []
    for label,study,country,cost,gdp,ratio,year,income,share in rows[1:]:
        if label:
            region = label.split('(')[1].rstrip(')')
        data.append((country,region,round(float(ratio.rstrip('%'))*10),
                     float(cost.replace(' ','')),float(gdp.replace(' ','')),
                     share[-1],float(share[:-2])))
    return data


def matches(vals,target):
    # Integer tenths, inclusive half-unit around target.
    return bool(vals) and 2*abs(sum(vals)-target*len(vals)) <= len(vals)


def recover(data):
    group = {c:r for c,r,*_ in data}
    if any(group[c]!=r for c,r,*_ in data):
        raise ValueError('ambiguous region')
    labels = sorted(set(group.values()))
    for size in range(3):
        for countries in itertools.combinations(sorted(group),size):
            for dest in itertools.product(*[[r for r in labels if r!=group[c]] for c in countries]):
                change = dict(zip(countries,dest))
                by = defaultdict(list)
                for c,r,x,*_ in data:
                    by[change.get(c,r)].append(x)
                if all(matches(by[r],v) for r,v in TARGET.items()):
                    yield change


def country_values(data):
    out = defaultdict(list)
    for country,_,ratio,*_ in data:
        out[country].append(ratio)
    return out


def summarize(data):
    groups = country_values(data)
    vals = [r[2] for r in data]
    return [len(vals),len(groups),round(mean(vals)/10,3),round(median(vals)/10,3),
            round(mean(map(mean,groups.values()))/10,3),sum(x>1000 for x in vals),
            *(sum(fn(v)>1000 for v in groups.values()) for fn in (min,mean,max))]


def main(root):
    data = load(root)
    maps = list(recover(data))
    print('compatible reallocations',maps,file=sys.stderr)
    alternative, = maps
    w = csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('mapping region rows countries row_mean row_median country_mean rows_above all_above mean_above any_above'.split())
    w.writerow(['SIV','all',*summarize(data)])
    for name,mapping in [('SIV',{}),('recovered',alternative)]:
        for region in sorted({r for _,r,*_ in data}):
            block = [v for v in data if mapping.get(v[0],v[1])==region]
            if block:
                w.writerow([name,region,*summarize(block)])
                if region=='SEAR':
                    w.writerow([name,'SEAR_without_Bangladesh',*summarize([v for v in block if v[0]!='Bangladesh'])])
    for label,subset in [('all',data),('same_year',[v for v in data if v[5]=='‡'])]:
        print(label,'income above',sum(v[6]>100 for v in subset),len(subset),file=sys.stderr)
    for index in [3,2]:
        result = pearsonr([r[4] for r in data],[r[index] for r in data])
        print(index,round(float(result[0]),6),round(float(result[1]),7),file=sys.stderr)


if __name__=='__main__':
    main(Path(sys.argv[1]))
