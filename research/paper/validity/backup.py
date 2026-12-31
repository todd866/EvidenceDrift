"""RemovAid endpoint sensitivity from aggregate counts, without reconstructing people."""
from pathlib import Path
from xml.etree import ElementTree as ET
from fractions import Fraction as F
from math import comb,sqrt,erfc
from itertools import product
from hashlib import sha256
import json,re

def verify():
    xml=Path("9527454.xml").read_bytes()
    assert sha256(xml).hexdigest()=="915793c5d3780e356e3105c2f547d240f8f3ecb35f87d4407539db8acda53209"
    doc=ET.fromstring(xml)
    tables=doc.findall('.//table-wrap')
    def row(table,i):
        r=tables[table-1].findall('.//tr')[i]
        return [' '.join(''.join(c.itertext()).split()) for c in r]
    def numbers(table,i):
        return [int(re.match(r'\d+',s)[0]) for s in row(table,i)[1:-1]]
    def yes(i,label):
        r=tables[1].findall('.//tr')
        start=next(j for j,t in enumerate(r) if label in ''.join(t.itertext()))
        assert row(2,start+2)[0]=='Yes'
        assert numbers(2,start+2)==i
    yes([0,0,0,0],"Any primary")
    yes([1,1,1,3],"Any secondary")
    yes([5,8,6,19],"Any non-safety")
    yes([0,2,3,5],"Implant breakage from incision")
    yes([0,6,3,9],"Implant newly broken")
    yes([5,0,1,6],"Wound still healing")
    assert numbers(2,7)==[70,73,72,215]
    assert [numbers(3,i) for i in (3,8,12)]==[[75,56,63,194],[75,61,67,203],[75,70,70,215]]
    assert [numbers(4,i)[-1] for i in (19,24,28,32)]==[22,10,18,0]
    body=" ".join("".join(doc.find("body").itertext()).split())
    for phrase in ["14 (9%) experienced implant breakage","One participant with implant breakage during extraction did not return","the upper one-sided 95% confidence bound","should be no more than 10%","3.9%","implant breakage or severing at time of removal"]:
        assert phrase in body,phrase
    assert sha256(Path("early/NCT04120337-SAP_000.pdf").read_bytes()).hexdigest()=="a615ca3d69ba4cb84c14c9a1e06d10bf87d1d6a82ed337f0953353a21aaee386"
    page=json.loads(Path("early/NCT04120337-SAP_000.json").read_text())[7]
    assert "implant breakage or severing at time of removal" in ' '.join(page.split())
    item=json.loads(Path("remov.json").read_bytes())["protocolSection"]["outcomesModule"]["primaryOutcomes"][0]
    assert "implant breakage or severing" in item["description"]
    assert "All implants were removed during the initial visit in all groups" in body
    assert numbers(2,23)==[70,74,72,216]
    assert numbers(2,35)==[70,73,72,215]
    assert numbers(3,4)==[75,77,73,225]
    print("Source checks passed")

def cdf(n,p,k):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
def rectangle(n,m,a,b):
    # Witness at the boundary p_device - p_standard = 0.10.
    return cdf(n,F(11,100),a)*(1-cdf(m,F(1,100),b-1))
def fm(n,m,a,b):
    # Farrington-Manning normal approximation using restricted MLE at the margin.
    lo,hi=0.,.90
    for _ in range(60):
        q=(lo+hi)/2
        p=q+.10
        score=(a-n*p)/(p*(1-p))+(b-m*q)/(q*(1-q))
        if score>0:lo=q
        else:hi=q
    se=sqrt(p*(1-p)/n+q*(1-q)/m)
    return erfc((.10-a/n+b/m)/se/sqrt(2))/2
def assess(label,n,m,low,high,c0,c1):
    vals=[(a/n-b/m,fm(n,m,a,b)) for a,b in product(range(low,high+1),range(c0,c1+1))]
    print(label,n,m,low,high,c0,c1,*(round(x,6) for col in zip(*vals) for x in (min(col),max(col))))
if __name__=="__main__":
    verify()
    print("intact_without_tools no_extra_tools no_scalpel any_equipment",119,128,140,150)
    print("device_denominator 150, extra tools 22, scalpel 10, forceps 18")
    print("scenario nD nS eventsD_min max eventsS_min max riskdiff_min max FMp_min max")
    assess("reported_secondary",145,70,2,2,1,1)
    assess("secondary_plus_breakage",145,70,12,15,1,1)
    assess("also_count_slow_healing",145,70,13,15,5,6)
    # One documented extraction break in a nonreturner. Table II does not say
    # whether the missing patch recipient had an incision break outside row 23.
    retained=set()
    for lost_patch_incision,wound_overlap in product((0,1),repeat=2):
        retained_injection=2+6-1
        retained_patch=3+3-lost_patch_incision
        if retained_patch+1-wound_overlap==6:
            retained.add(retained_injection+retained_patch)
    assert retained=={12,13}
    assess("include_documented_nonreturner",146,70,13,16,1,1)
    assert rectangle(146,70,13,1)>F(1,20)
    assess("secondary_plus_breakage_full_cohort_unknown",150,75,14,20,1,6)
    # The two reports of failure can be reconciled by inclusion-exclusion.
    # Of 31 failures, 22 required tools and 14 broke. All 9 failures without
    # tools are breakages under the nested definitions.
    assert 31-(150-128)==9 and 14-9==5 and 150-22==128
    four=(cdf(145,F(11,100),12)-cdf(145,F(11,100),10))*(cdf(70,F(1,100),2)-cdf(70,F(1,100),0))
    assert four>F(1,20)
    print("four null cells",float(four))
    print("minimum standard events for FM P < .05 by device count, full cohort")
    print([(x,next((y for y in range(1,7) if fm(150,75,x,y)<.05),None)) for x in range(14,21)])
    bound=rectangle(145,70,12,1)
    small=cdf(145,F(1,10),2)
    assert bound>F(1,20)>small
    print("boundary mass at 11% and 1%",float(bound))
    print("upper null tail probability for X <= 2 at 10%",float(small))
