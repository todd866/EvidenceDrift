"""Audit the two triangles in each league table without access to study extracts."""
from hashlib import sha256
import re
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import numpy as np
import pymupdf
from scipy.stats import norm
from scipy.stats.qmc import Sobol

REVIEW = "PMC12488206"
TRIAL = "PMC10801214"
PDF_SHA = "4f5338d1c8adda01d3e9ee3f5fa33843d750a5ad9fe6e998f864c937a2b98412"
NAMES = ["IM", "IM+hCG", "IM+VS", "DYD", "DYD+GnRHa", "DYD+hCG", "VG", "VS", "VS+hCG"]


def fetch(key, ext):
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}.1/{key}.1.{ext}"
    with urlopen(url, timeout=25) as response:
        return response.read()


def extract(page, start, step):
    out = {}
    words = page.get_text("words")
    for j,(x,y,X,Y,s,*_) in enumerate(words):
        if not re.fullmatch(r"\d+\.\d{3}",s):
            continue
        i = round(((y+Y)/2-start)/step)
        k = round(((x+X)/2-77)/55.2)
        if not (0<=i<=8 and 0<=k<=8):
            continue
        a,b,c,e,ci,*_=words[j+1]
        match=re.match(r"\(([0-9.]+)–([0-9.]+)\)",ci)
        if not match or abs((a+c-x-X)/2)>5 or not 0<(b+e-y-Y)/2<16 or (i,k) in out:
            raise ValueError((i,k,s,ci))
        out[i,k]=(float(s),*map(float,match.groups()))
    return out


def triangle(cells, indices, upper):
    return [[cells[j,i] if upper else cells[i,j] for j in indices[:k]]
            for k,i in enumerate(indices) if k]

def panels(raw):
    if sha256(raw).hexdigest()!=PDF_SHA:
        raise ValueError("review PDF changed")
    with pymupdf.open(stream=raw,filetype="pdf") as pdf:
        first = extract(pdf[5],70,25.7)
        second = extract(pdf[7],482,26.2)
    if (len(first),len(second)) != (43,64):
        raise ValueError("check league table mappings")
    for name,cells,indices,upper in [
        ("combined",first,range(8),True),
        ("birth",first,[0,1,2,3,6,7],False),
        ("clinical",second,range(9),False),
        ("loss",second,[0,2,3,4,5,6,7,8],True),
    ]:
        yield name,[NAMES[i] for i in indices],triangle(cells,indices,upper),1 if upper else -1


def recover(table):
    n = len(table)+1
    v = np.zeros((n,n))
    z = np.zeros((n,n))
    for i,row in enumerate(table,1):
        if len(row)!=i:
            raise ValueError("incomplete league table")
        for j,(odds,lo,hi) in enumerate(row):
            if not 0 < lo < odds < hi:
                raise ValueError("invalid odds interval")
            v[i,j]=v[j,i]=(np.log(hi/lo)/3.92)**2
            z[i,j]=np.log(odds)
            z[j,i]=-z[i,j]
    return z,v


def distribution(table, sign, ref=0, power=17, seed=17):
    z,v = recover(table)
    cov = (v[:,ref,None]+v[None,ref,:]-v)/2
    free = [i for i in range(len(z)) if i!=ref]
    chol = np.linalg.cholesky(cov[np.ix_(free,free)])
    draws = norm.ppf(Sobol(len(free),seed=seed).random_base2(power))
    x = np.zeros((len(draws),len(z)))
    x[:,free] = draws @ chol.T
    x = sign*(x + z[:,ref])
    top = np.bincount(x.argmax(axis=1),minlength=len(z))/len(x)
    score = np.array([np.mean([norm.cdf(sign*(z[i,ref]-z[j,ref])/np.sqrt(v[i,j]))
                               for j in range(len(z)) if j!=i]) for i in range(len(z))])
    return 100*top,100*score


def trial_counts(raw):
    root = ET.fromstring(raw)
    table = root.findall(".//table-wrap")[2]
    rows = [[" ".join("".join(c.itertext()).split()) for c in r] for r in table.findall(".//tr")]
    if rows[0][1:3] != ["Control group","Treatment group"]:
        raise ValueError("arm labels changed")
    for outcome in ("Live birth rate (%)","Clinical pregnancy rate (%)"):
        row, = [r for r in rows if r[0] == outcome]
        yield [tuple(map(int,cell.split()[0].split("/"))) for cell in row[1:3]]


def permutations(control, treatment):
    b,m = control
    a,n = treatment
    return [a*(m-b)/(b*(n-a)), b*(n-a)/(a*(m-b)),
            a*(n-b)/(b*(m-a)), b*(m-a)/(a*(n-b))]


def verify_trials():
    for pmid, expected in [
        ("36000704",["neither oral progesterone nor any other medication",
                     "improvement in pregnancy outcomes (very low-certainty evidence)"]),
        ("33992421",["only vaginal progesterone (27%)","intramuscular progesterone (44%)",
                     "combination treatment (46%)"]),
        ("27761732",["GnRH-α (25%)","hCG (17%)"]),
    ]:
        url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:"
               +pmid+"%20AND%20SRC:MED&format=json&resultType=core")
        import json
        with urlopen(url,timeout=25) as response:
            row, = json.load(response)["resultList"]["result"]
        abstract = " ".join(row["abstractText"].split()).replace(" %","%")
        if row["id"] != pmid or not all(x in abstract for x in expected):
            raise ValueError("recheck trial abstract "+pmid)


def replay():
    from citation_groups import verify_group
    verify_group(fetch("PMC13288532","xml"),"high-level clinical evidence",
                 {"CIT0008":"40746270","CIT0009":"36000704"})
    verify_trials()
    tabs = list(panels(fetch(REVIEW,"pdf")))
    for name,labels,tri,sign in tabs:
        top,score = distribution(tri,sign,power=18)
        z,v = recover(tri)
        residual = abs(z-z[:,0,None]-z[None,0,:])
        print(name,"top",labels[top.argmax()],np.round(top,2))
        print("SUCRA",labels[score.argmax()],np.round(score,2),"max log residual",round(float(residual.max()),5))
        if name=="clinical":
            winners = []
            for ref in range(len(z)):
                _,s = distribution(tri,sign,ref,power=8)
                winners.append(labels[s.argmax()])
            print("mean-rank leaders by anchor",winners)
            print("direct leaf match",z[5,4],np.log((17*75)/(25*83)))
            if winners!=["VS"]*8+["DYD"]:
                raise ValueError("reference sensitivity changed")
        if name=="birth":
            reverse, _ = distribution(tri,-sign,power=18)
            print("sensitivity only, reversed birth",np.round(reverse,3))
    for index,arms in zip((1,2),trial_counts(fetch(TRIAL,"xml")),strict=True):
        target = tabs[index][2][0][0][0]
        values = permutations(*arms)
        print(arms, target, np.round(values,6))
        if [round(v,3)==target for v in values]!=[False,False,True,False]:
            raise ValueError("bridge check changed")


if __name__=="__main__":
    replay()
