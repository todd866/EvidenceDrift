"""Cross-study checks at cranium level. Only aggregate outputs."""
from fractions import Fraction as Q
import csv
import sys
import json
import hashlib
from itertools import combinations, product
import re
import subprocess
import pymupdf

WEST = "0220464"
EAST = "0189390"
SHA = {WEST:"55c4e479d5af521b057d506d085856d309f577f1ce0581c4eafa9c54d2036218",
       EAST:"6446178098c29e90d67a7e96fb8835c08534f13b3718ad1108c6342d83ce7aef"}
# Archaeological designations in order of increasing Table 1 brow index.
# None marks a score without an ear link. No specimen-level index values.
ORDER = (None,"Chancelade 1","Brno 2","Qafzeh 9","Liujiang 1","Minatogawa 1",
         "Cro-Magnon 1","Minatogawa 4",None,"Ohalo 2","ZKD-UC 101",None,None,
         "Oberkassel 1",None,None,"Qafzeh 6",None,"Mladeč 5","Skhul 5",None,None)
EARLY = {"Qafzeh 6","Qafzeh 9","Skhul 5"}
E_NAMES = {"Liujiang 1","Minatogawa 1","Minatogawa 4","ZKD-UC 101"}


def source(key):
    url = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone."+key+".s001"
    data = subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","60",url])
    assert hashlib.sha256(data).hexdigest() == SHA[key]
    with pymupdf.open(stream=data,filetype="pdf") as doc:
        return " ".join(" ".join(doc[i].get_text().split()) for i in
                        ([2] if key==EAST else [2,3,4]))


def grades():
    west,east = source(WEST),source(EAST)
    result = {}
    for key in filter(None, ORDER):
        if key in E_NAMES:
            line = east.split(key+" rt ",1)[1]
            line = re.split(r" (?:Minatogawa [124]|Wajak 1|ZKD-UC 102) rt ",line,maxsplit=1)[0]+" "
            right = int(re.search(r" (\d) ",line)[1])
            second = re.match(r".*? \d (?:CT |cast |\[4\]; cast )?lt .*? (\d) ",line)
            result[key] = (right,int(second[1])) if second else (right,)
        else:
            line = west.split(key+" ",1)[1].split("[",1)[0]
            n = 2 if line.split()[1:3]==["rt","lt"] else 1
            g = re.search(r" ((?:[0-3] ){"+str(n)+r"})(?:cast|photo|original|CT)",line)
            result[key] = tuple(map(int,g[1].split()))
    return result


def check_table(path):
    # Optional independent transcription with site, specimen and brow fields.
    with open(path) as file:
        rows = list(csv.DictReader(file,delimiter="\t"))
    keys = {"Chancelade1":"Chancelade 1","Brno2":"Brno 2","Qafzeh9":"Qafzeh 9",
            "Liujiang1":"Liujiang 1","Minatogawa1":"Minatogawa 1",
            "CroMagnon1":"Cro-Magnon 1","Minatogawa4":"Minatogawa 4",
            "OhaloH2":"Ohalo 2","Zhoukoudian101":"ZKD-UC 101",
            "Oberkassel1":"Oberkassel 1","Qafzeh6":"Qafzeh 6",
            "Mladec5":"Mladeč 5","Skhul5":"Skhul 5"}
    ordered = sorted((Q(r["brow"])*10,keys.get(r["site"]+r["specimen"]))
                     for r in rows if r["brow"]!=".")
    assert tuple(k for _,k in ordered)==ORDER
    assert len(set(v for v,k in ordered))==22
    assert [sum(v for v,k in ordered if k in group) for group in
            (EARLY,set(keys.values())-EARLY-E_NAMES,E_NAMES,E_NAMES-{"ZKD-UC 101"})] == [4103,6352,3757,2708]


def bounds(n,examined,tenths):
    hits, = [v for v in range(examined+1)
             if abs(Q(1000*v,examined)-tenths) < Q(1,2)]
    return hits,(hits+1)//2,min(n,hits+2*n-examined)


def modern():
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
           "query=EXT_ID:18603582%20AND%20SRC:MED&resultType=core&format=json")
    raw = subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","60",url])
    text = json.loads(raw)["resultList"]["result"][0]["abstractText"]
    assert all(t in text for t in ("92 kayakers","65 control","154 kayakers","115 controls","69.5%","1.7%"))
    print("positive ears and limits on people affected including exclusions")
    for n,ears,t in [(92,154,695),(65,115,17)]:
        print(n,*bounds(n,ears,t))


def wins(labels):
    # Positive growth paired with a strictly smaller brow index.
    return sum(sum(1-x for x in labels[i+1:]) for i,v in enumerate(labels) if v)


def report(label,seq):
    a,b = sum(seq),len(seq)-sum(seq)
    print(label,a,b,"lower pairs",wins(seq),"of",a*b)
    if a*b and label in ("pooled","within east","later"):
        values = [wins([int(i in ids) for i in range(len(seq))])
                  for ids in combinations(range(len(seq)),a)]
        print("assignments at least this many",sum(v>=wins(seq) for v in values),"of",len(values))


def sensitivity(label, seq):
    values = []
    for fill in product((0,1),repeat=seq.count(None)):
        it = iter(fill)
        x = [next(it) if v is None else v for v in seq]
        denom = sum(x)*(len(x)-sum(x))
        values.append((Q(wins(x),denom),sum(fill)))
    print(label,"assignments",len(values),"limits",min(values)[0],max(values)[0],
          "fewest extra positives for reversal", min((n for v,n in values if 2*v<1),default="none"))


def run(g):
    assert len(g)==13 and len(ORDER)==22
    names = list(filter(None,ORDER))
    for label, keys in [("pooled",names),("later",[k for k in names if k not in EARLY]),
                        ("within east",[k for k in names if k in E_NAMES]),
                        ("within west",[k for k in names if k not in E_NAMES]),
                        ("two sides",[k for k in names if len(g[k])==2]),
                        ("omit Minatogawa",[k for k in names if not k.startswith("Minatogawa")]),
                        ("omit Ohalo",[k for k in names if k!="Ohalo 2"])]:
        report(label,[int(max(g[k])>0) for k in keys])
    report("both positive among two sides",[int(min(g[k])>0) for k in names if len(g[k])==2])
    report("grade 2+",[int(max(g[k])>=2) for k in names])
    assert {k for k in names if max(g[k])} == E_NAMES-{"ZKD-UC 101"}
    # Table 1 aggregate sums in tenths, early west, later west, east, positive.
    ew,lw,east,pos = 4103,6352,3757,2708
    print("means positive negative later-negative",*(round(x,3) for x in
          (pos/30,(ew+lw+east-pos)/100,(lw+east-pos)/70)))
    sensitivity("unlinked",[int(max(g[k])>0) if k else None for k in ORDER])
    sensitivity("unseen side",[1 if max(g[k]) else 0 if len(g[k])==2 else None for k in names])


if __name__=="__main__":
    if len(sys.argv)>1:
        check_table(sys.argv[1])
    run(grades())
    modern()
