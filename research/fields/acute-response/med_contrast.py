"""OSF gtezd, D.1. Counts use printed arms, no reconstructed patient records."""
import collections, hashlib, math, re, subprocess, sys
from pathlib import Path
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == '42defc74c2c02f9b50e504023069b232da64a7b4dbd7e2791d01a40783cbc6ba'
text = subprocess.check_output(['pdftotext','-layout',sys.argv[1],'-'],text=True)
lines = text.split('D. Characteristics of included studies')[-1].split('E. Classification of interventions')[0].splitlines()
data = collections.defaultdict(lambda:[[],[]])
for i,line in enumerate(lines):
    label = re.search(r"Response imputed|Response at 1-year|author(?:s'|'s) definition",line)
    if not label:
        continue
    name,rest = re.split(r'\s+[BC]\s+',line,maxsplit=1)
    code = rest.split()[0]
    if '->' not in code:
        code += lines[i+1].strip().split()[0]
    if code!='TAU->nat' and not code.endswith('+TAU->nat'):
        continue
    n = int(re.search(r'\s(?:DSM\S*|ICD\S*|RDC|Feighn)\s+(\d+)\s',rest)[1])
    med,acute,end,complete,k = line[:label.start()].split()[-5:]
    data[name.strip()][int(code=='TAU->nat')].append((n,int(k),None if med=='*' else float(med)))

def effect(left,right):
    a,b = [(sum(x[1] for x in arm),sum(x[0]-x[1] for x in arm)) for arm in (left,right)]
    cells = a+b
    i,j,k,l = [v+0.5 for v in cells] if min(cells)==0 else cells
    return math.log(i*l/(j*k)), sum(1/v for v in (i,j,k,l))

def pool(rows,tau2):
    weights = [1/(v+tau2) for y,v in rows]
    center = sum(y*w for (y,v),w in zip(rows,weights))/sum(weights)
    return [round(math.exp(center+z/math.sqrt(sum(weights))),4) for z in (0,-1.96,1.96)]

groups=collections.defaultdict(list)
for left,right in data.values():
    if not left or not right:
        continue
    assert len(right)==1
    meds=[x[2] for x in left+right]
    if None in meds:
        key='unknown'
    elif max(meds[:-1])<meds[-1]:
        key='lower'
    elif min(meds[:-1])>meds[-1]:
        key='higher'
    else:
        key='tie_or_mixed'
        assert max(meds[:-1])==meds[-1]
    groups[key].append((sum(x[0] for x in left+right),len(left),effect(left,right)))
assert {k:len(v) for k,v in groups.items()}=={'lower':8,'higher':3,'unknown':8,'tie_or_mixed':3}
for key,group in groups.items():
    print(key,len(group),sum(r[0] for r in group),sum(r[1] for r in group))
for keys in (list(groups),['lower'],['lower','tie_or_mixed'],['lower','tie_or_mixed','higher']):
    rows=[x[2] for key in keys for x in groups[key]]
    print(keys,len(rows),[pool(rows,t) for t in [0,.196,.4]])
    loo=[pool(rows[:j]+rows[j+1:],.196)[0] for j in range(len(rows))]
    print('leave one out',min(loo),max(loo))

    if len(rows)==22:
        print('21-study sets rounding to 1.98',sum(abs(x-1.98)<.005 for x in loo))
        print('closest',min(loo,key=lambda x:abs(x-1.98)))
