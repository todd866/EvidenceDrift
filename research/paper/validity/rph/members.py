"""Pair each event with its own population before pooling. No row output."""
import xml.etree.ElementTree as ET
import openpyxl
from urllib.request import urlopen
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
def download(name):
    url='https://pmc-oa-opendata.s3.amazonaws.com/PMC12193059.1/pmed.1004630.'+name
    with urlopen(url,timeout=20) as response:
        raw=response.read()
    if sha256(raw).hexdigest()!=HASHES[name]:
        raise ValueError("source changed: "+name)
    return raw


HASHES = {
    "s002.docx":"5822e9a33d8a7517d6cf5dc7cf2a639ee517ec9fa517299495345e9bf8d98e63",
    "s010.xlsx":"69939e860bb8275a98f737772c149b402770a352525226586d655110a5b1c54c",
}
from horizon import LIVE,LOSS,PE,mkh
from cfas import pool,effect
from math import exp

def restrict(rows, sizes):
    return tuple((a,n,c,m) for (a,_,c,_),(n,m) in zip(rows,sizes,strict=True))

BIRTH = restrict(LIVE,[(242,227),(109,113),(394,340),(754,476),
                       (178,206),(343,410),(237,234),(262,273)])
MISC = restrict(LOSS,[(242,227),(145,151),(84,92),(109,113),(394,340),(754,476),
                      (57,59),(178,206),(343,410),(237,234),(262,273)])

def change(rows,index,counts):
    return rows[:index]+(counts,)+rows[index+1:]


def count(rows):
    # Keys are assignment, adherent flag. Totals, births, losses, clinical pregnancies.
    cells = {(a,p):[0]*4 for a in (0,1) for p in (0,1)}
    for a,actual,p,b,c,l in rows:
        if actual not in range(4) or any(x not in (0,1) for x in (a,p,b,c,l)):
            raise ValueError("unknown indicator")
        if p!=int(a==actual):
            raise ValueError("adherence mismatch")
        for i,x in enumerate((1,b,l,c)):
            cells[a,p][i]+=x
    return cells


def read_trial():
    from contextlib import closing
    with closing(openpyxl.load_workbook(BytesIO(download("s010.xlsx")),read_only=True)) as wb:
        data=wb["data"].values
        headers=next(data)
        idx=(1,2,3,34,38,39)
        if [headers[i].split("：")[0].split(":")[0] for i in idx]!=[
                "allocated group","protocol actually implemented","compliance to protocol",
                "Live birth","Clinical pregnancy","Miscarriage"]:
            raise ValueError("check indicator mapping")
        cells=count(tuple(row[i] for i in idx) for row in data)
    with ZipFile(BytesIO(download("s002.docx"))) as z:
        doc=ET.fromstring(z.read("word/document.xml"))
    table={}
    for tr in doc.findall(".//{*}tr"):
        cols=["".join(c.itertext()) for c in tr.findall("{*}tc")]
        if cols[0] in ("Live birth","Miscarriage"):
            table[cols[0]]=tuple(int(cols[i].split()[0]) for i in (2,1,5,4))
    if table!={"Live birth":pair(cells,1),"Miscarriage":pair(cells,2,3)}:
        raise ValueError("trial supplement disagrees")
    if pair(cells,1,all_assigned=True)!=LIVE[5] or pair(cells,2,all_assigned=True)!=LOSS[8]:
        raise ValueError("check ITT rows")
    return cells


def pair(cells,event,den=0,all_assigned=False):
    return tuple(sum(cells[a,p][i] for p in ((0,1) if all_assigned else (1,)))
                 for a in (0,1) for i in (event,den))


def retained(assigned,restricted):
    """Count changed rows and arms where all event counts survived restriction."""
    changed = same = arms = 0
    for old,new in zip(assigned,restricted,strict=True):
        if any(not (0<=new[j]<=new[j+1]<=old[j+1]) for j in (0,2)):
            raise ValueError("invalid restriction")
        if old[1::2]!=new[1::2]:
            changed+=1
            same+=old[::2]==new[::2]
            arms+=sum(old[j+1]>new[j+1] and old[j]==new[j] for j in (0,2))
    return changed,same,arms


if __name__=="__main__":
    print("changed, identical numerators, arms",retained(LIVE,BIRTH),retained(LOSS,MISC))
    cells=read_trial()
    print("assigned by adherence",cells)
    for rows,k,new in [(BIRTH,5,pair(cells,1)),(MISC,8,pair(cells,2)),
                       (PE,0,(4,306,7,285))]:
        for r in (rows,change(rows,k,new)):
            print(r[k],exp(effect(r[k])[0]),pool(r)[:6],mkh(r))
