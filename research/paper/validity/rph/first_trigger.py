"""Recover exact integer diagnostic cells from rounded Swedish registry summaries."""
import hashlib
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from cap_screen import text


def unique(n,pct):
    tick=int(pct.replace('.',''))
    if len(pct.partition('.')[2])!=1:
        raise ValueError('expected one decimal')
    options=[k for k in range(n+1) if abs(2000*k-2*n*tick)<=n]
    if len(options)!=1:
        raise ValueError(options)
    return options[0]


def trace(folder):
    path=folder/'PMC8917734.xml'
    if hashlib.sha256(path.read_bytes()).hexdigest()!='cbd224b870f4aa55f7309bd46dc25fa913b0bbe1afaa53bcff14e95cf379bb37':
        raise ValueError('source changed')
    d=ET.parse(path)
    t=d.findall('.//table-wrap')[1]
    for anchor in ['only the criterion with the lowest number was recorded',
                   '47 of 421 patients','102 of 205 patients','MCC, six patients',
                   'Of 72 activations of no. 20, only 7 patients were > 60 years old',
                   '5 of those had an NISS> 15','Trauma Alert (n = 116)']:
        if anchor not in text(d.find('body')):
            raise ValueError(anchor)
    results={}
    for row in t.findall('.//tr'):
        label=text(row[0])
        if label not in ('All Criteria','Trauma Alert (no. 1–16)',
                         'Trauma Alert + Trauma Response (no. 1–22)','20.'):
            continue
        sens,spec,ppv=[text(c).split()[0] for c in row[-3:]]
        tp=unique(163,sens)
        fp=463-unique(463,spec)
        if unique(tp+fp,ppv)!=tp:
            raise ValueError('PPV mismatch')
        results[label]=(tp,fp,ppv)
    if len(results)!=4:
        raise ValueError('missing comparison')
    return results


if __name__=='__main__':
    print(trace(Path(sys.argv[1])))
