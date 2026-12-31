"""Aggregate playback summaries from supplementary tables S1 and S3."""
import hashlib
from fractions import Fraction as Q
import re
from statistics import median
import subprocess
import pymupdf

URL = "https://ars.els-cdn.com/content/image/1-s2.0-S0960982223011697-mmc1.pdf"
SHA = "2ed971bb4d500ae511a32f6f72fec47b5dddd7c26778214e38e566ac33762b53"
NAMES = ("impala elephant duiker warthog hyena giraffe buffalo nyala zebra rhinoceros "
         "hippopotamus kudu dog steenbok waterbuck leopard wildebeest lion mesocarnivores").split()
CARN = set("hyena dog leopard lion".split())


def source():
    raw = subprocess.check_output(["curl","-fsSL","--retry","2",URL])
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError("Check version")
    with pymupdf.open(stream=raw,filetype="pdf") as doc:
        counts = " ".join(doc[1].get_text().lower().split()).split("banded")[0]
        results = [s.strip().lower().strip("*") for s in doc[3].get_text().splitlines()]
    chunks = re.findall(r"([^0-9]+)((?:[0-9]+\s+){10})",counts)
    assert len(chunks)==len(NAMES)
    for name,(label,nums) in zip(NAMES,chunks):
        assert name in label
        n = list(map(int,nums.split()))
        i = results.index("african wild dog" if name=="dog" else name)
        row = results[i+1:i+12]
        run = Q(row[4])-Q(row[3])
        ratio = Q(row[8])/Q(row[7])
        u = Q(row[9])
        assert 0<=u<=n[8]*n[9]
        yield name, n[8], n[9], run, ratio, u, row[10]


def describe(rows):
    ratios = [r[4] for r in rows]
    return (len(rows),sum(r[3]>0 for r in rows),sum(x<1 for x in ratios),
            sum(r[3]>0 and r[4]<1 for r in rows),float(median(ratios)))


def fmt(x):
    return f"{float(x):.4f}"


def available(visits, delay, cycle=24):
    excluded = {(v+i)%cycle for v in visits for i in range(delay+1)}
    return cycle-len(excluded)


if __name__=="__main__":
    data = list(source())
    print("category time_bouts_lion human run_H-L_pp median_time_H/L absolute_U_departure_from_half p_time")
    for name,l,h,run,ratio,u,p in data:
        print(name,l,h,float(run),fmt(ratio),fmt(abs(u/(l*h)-Q(1,2))),p)
    print("group n run_more shorter both median_ratio")
    carn = [r for r in data if r[0] in CARN]
    prey = [r for r in data if r[0] not in CARN|{"mesocarnivores"}]
    for name,group in [("all",data),("other_14",prey),("four_carnivores",carn),
                       ("at_least_20_both",[r for r in data if min(r[1:3])>=20])]:
        print(name,*describe(group)[:-1],fmt(describe(group)[-1]))
    for group in (prey,carn):
        med = [describe(group[:i]+group[i+1:])[-1] for i in range(len(group))]
        print("omit one median range",fmt(min(med)),fmt(max(med)))
    print("visits delay hours_open")
    for label,visits in [("together",[22,23,0,1]),("spaced",[0,6,12,18])]:
        for delay in (0,1,3,5):
            print(label,delay,available(visits,delay))
