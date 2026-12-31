"""Replay the registry validation paper's table as printed and ledger counts separately."""
import hashlib
from math import erfc,sqrt
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from cap_screen import text


def pearson(a,b,n,m):
    x=(n+m)*(a*m-b*n)**2/(n*m*(a+b)*(n+m-a-b))
    return x,erfc(sqrt(x/2))


def validation(folder):
    path=folder/'PMC9942627.xml'
    if hashlib.sha256(path.read_bytes()).hexdigest()!='9409b4f6a522e5a2f16d3ac3e10d6968bcc8045250471c97c49ee7fdf8e3e750':
        raise ValueError('source changed')
    d=ET.parse(path)
    body=text(d.find('body'))
    for anchor in ['registered (39/88)','None of the missed patients were severely injured',
                   'or had initiated the highest level of trauma call','two randomly selected weeks']:
        if anchor not in body:
            raise ValueError(anchor)
    header,*rows=d.find('.//table-wrap').findall('.//tr')
    if '120' not in text(header[1]) or '9389' not in text(header[2]) or 'P value' not in text(header[3]):
        raise ValueError('wrong table')
    for row in rows:
        a,b=[int(text(c).split()[0]) for c in row[1:3]]
        x,p=pearson(a,b,120,9389)
        yield a,b,float(text(row[3])),round(x,3),round(p,3)


if __name__=='__main__':
    rows=list(validation(Path(sys.argv[1])))
    if len(rows)!=3 or any(shown!=x or shown==p for a,b,shown,x,p in rows):
        raise ValueError(rows)
    print('registry table',rows)
